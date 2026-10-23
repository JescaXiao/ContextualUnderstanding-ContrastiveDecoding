#!/usr/bin/env python3
import argparse
import ast
import csv
import json
import random
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Sequence

import numpy as np

from config import ExperimentConfig, METHODS


# NQ long-answer contexts can exceed csv's default 128 KiB field limit.
csv.field_size_limit(sys.maxsize)


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Lightweight NQ closed/open/CAD/MICD runner")
    p.add_argument("--model-name", default=ExperimentConfig.model_name)
    p.add_argument("--dataset", default=ExperimentConfig.dataset, choices=("NQ",))
    p.add_argument("--input-file", required=True)
    p.add_argument("--output-dir", default="outputs/experiment1")
    p.add_argument("--sample-size", type=int, default=ExperimentConfig.sample_size)
    p.add_argument("--alpha", type=float, default=1.0)
    p.add_argument("--top-k", type=int, default=10)
    p.add_argument("--max-new-tokens", type=int, default=15)
    p.add_argument("--max-input-tokens", type=int, default=2048)
    p.add_argument("--seed", type=int, default=2023)
    p.add_argument("--device", default="cuda")
    p.add_argument("--dtype", choices=("float32", "float16", "bfloat16"), default="bfloat16")
    p.add_argument("--save-full-logits", choices=("none", "micd", "all"), default="all")
    return p.parse_args()


def _parse_answers(value: Any) -> List[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(x) for x in value]
    text = str(value).strip()
    for parser in (json.loads, ast.literal_eval):
        try:
            parsed = parser(text)
            if isinstance(parsed, list):
                return [str(x) for x in parsed]
        except (ValueError, SyntaxError, json.JSONDecodeError):
            pass
    return [text]


def _gold_context(row: Dict[str, Any]) -> str:
    value = row.get("gold_ctx")
    if value is None or not str(value).strip():
        raise ValueError(
            "NQ input must contain a non-empty 'gold_ctx' column; "
            "普通 retrieved context cannot be used as c+."
        )
    return str(value).strip()


def load_rows(input_file: str) -> List[Dict[str, Any]]:
    with open(input_file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        required = {"question", "gold_ctx"}
        missing = required - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"NQ TSV is missing required columns: {sorted(missing)}")
        if not ({"answers", "ans"} & set(reader.fieldnames or [])):
            raise ValueError("NQ TSV must contain an 'answers' or 'ans' column.")
        rows = list(reader)
    if not rows:
        raise ValueError(f"Input file is empty: {input_file}")
    for row in rows:
        if not row.get("question"):
            raise ValueError("Every input row must contain a non-empty 'question' column.")

    for row in rows:
        row["answers_list"] = _parse_answers(row.get("answers") or row.get("ans"))
        if not row["answers_list"]:
            raise ValueError(f"No answers found for question: {row['question']}")
        row["gold_context"] = _gold_context(row)
    return rows


def attach_counterfactual_contexts(rows: Sequence[Dict[str, Any]]) -> None:
    if len(rows) < 2:
        raise ValueError("At least two questions are required to construct c- from another question.")
    for i, row in enumerate(rows):
        other_index = next(
            (
                j
                for j, candidate in enumerate(rows)
                if j != i
                and candidate["question"] != row["question"]
                and candidate["gold_context"] != row["gold_context"]
            ),
            None,
        )
        other = rows[other_index] if other_index is not None else None
        if other is None:
            raise ValueError(
                f"Could not find a valid c- for row {i}: no other question has a different gold context."
            )
        row["negative_context"] = other["gold_context"]
        row["negative_question"] = other["question"]
        row["negative_example_index"] = other_index


def prompt(tokenizer, question: str, context: Optional[str] = None) -> str:
    content = (
        f"Answer based on context:\n\n{context}\n\n{question}"
        if context is not None
        else f"Answer the following question:\n\n{question}"
    )
    if not getattr(tokenizer, "chat_template", None):
        raise RuntimeError("Qwen3 tokenizer has no chat template; refusing non-chat generation.")
    return tokenizer.apply_chat_template(
        [{"role": "user", "content": content}],
        tokenize=False,
        add_generation_prompt=True,
        enable_thinking=False,
    )


def decoding_scores(z0, zp, zm, method: str, alpha: float):
    if method == "closed_book":
        return z0
    if method == "open_book":
        return zp
    if method == "cad":
        return (1.0 + alpha) * zp - alpha * z0
    if method == "micd":
        return z0 + alpha * (zp - zm)
    raise ValueError(f"Unknown method: {method}")


def _dtype(torch, name: str):
    return {"float32": torch.float32, "float16": torch.float16, "bfloat16": torch.bfloat16}[name]


def _topk(values, tokenizer, k: int):
    probs = values.softmax(dim=-1)
    top_probs, top_ids = torch_topk(probs, k)
    return {
        "token_ids": top_ids.tolist(),
        "tokens": [tokenizer.convert_ids_to_tokens(int(x)) for x in top_ids.tolist()],
        "probabilities": [float(x) for x in top_probs.tolist()],
    }, probs


def torch_topk(values, k: int):
    return values.topk(min(k, values.shape[-1]))


def _combined_topk(values, tokenizer, k: int):
    """Record raw combined scores and probabilities for CAD/MICD."""
    top_scores, top_ids = torch_topk(values, k)
    probabilities = values.softmax(dim=-1)
    return {
        "token_ids": top_ids.tolist(),
        "tokens": [tokenizer.convert_ids_to_tokens(int(x)) for x in top_ids.tolist()],
        "scores": [float(x) for x in top_scores.tolist()],
        "probabilities": [float(probabilities[int(x)]) for x in top_ids.tolist()],
    }


def generate_trace(
    model,
    tokenizer,
    streams: Dict[str, str],
    gold_answers: Sequence[str],
    method: str,
    cfg: ExperimentConfig,
    torch,
):
    encoded = {}
    tokenizer.truncation_side = "left"
    for name, text in streams.items():
        item = tokenizer(
            text,
            return_tensors="pt",
            add_special_tokens=False,
            truncation=True,
            max_length=cfg.max_input_tokens,
        )
        encoded[name] = {k: v.to(cfg.device) for k, v in item.items()}

    full = {name: [] for name in ("z0", "zp", "zm")}
    selected = []
    selected_probs = {name: [] for name in ("z0", "zp", "zm")}
    topk = {name: [] for name in ("z0", "zp", "zm")}
    contrastive_topk = {name: [] for name in ("cad", "micd")}
    generated_ids: List[int] = []
    gold_aliases = []
    for answer in gold_answers:
        token_ids = tokenizer(answer, add_special_tokens=False)["input_ids"]
        gold_aliases.append(
            {
                "answer": answer,
                "token_ids": token_ids,
                "tokens": tokenizer.convert_ids_to_tokens(token_ids),
                "probabilities": {key: [] for key in ("z0", "zp", "zm")},
            }
        )

    with torch.inference_mode():
        for step in range(cfg.max_new_tokens):
            logits = {}
            for name, key in (("base", "z0"), ("relevant", "zp"), ("irrelevant", "zm")):
                output = model(**encoded[name])
                logits[key] = output.logits[:, -1, :].float()[0]
                record, probs = _topk(logits[key], tokenizer, cfg.top_k)
                topk[key].append(record)
            for alias in gold_aliases:
                for key in ("z0", "zp", "zm"):
                    if step < len(alias["token_ids"]):
                        token_id = alias["token_ids"][step]
                        alias["probabilities"][key].append(
                            {"token_id": token_id, "token": tokenizer.convert_ids_to_tokens(token_id),
                             "probability": float(logits[key].softmax(dim=-1)[token_id])}
                        )
                    else:
                            alias["probabilities"][key].append(None)
            cad_scores = decoding_scores(logits["z0"], logits["zp"], logits["zm"], "cad", cfg.alpha)
            micd_scores = decoding_scores(logits["z0"], logits["zp"], logits["zm"], "micd", cfg.alpha)
            contrastive_topk["cad"].append(_combined_topk(cad_scores, tokenizer, cfg.top_k))
            contrastive_topk["micd"].append(_combined_topk(micd_scores, tokenizer, cfg.top_k))
            if cfg.save_full_logits == "all" or (cfg.save_full_logits == "micd" and method == "micd"):
                for key in ("z0", "zp", "zm"):
                    full[key].append(logits[key].cpu().numpy())
                full.setdefault("zp_minus_z0", []).append((logits["zp"] - logits["z0"]).cpu().numpy())
                full.setdefault("zp_minus_zm", []).append((logits["zp"] - logits["zm"]).cpu().numpy())
            scores = decoding_scores(logits["z0"], logits["zp"], logits["zm"], method, cfg.alpha)
            token_id = int(torch.argmax(scores))
            generated_ids.append(token_id)
            selected.append({
                "token_id": token_id,
                "token": tokenizer.convert_ids_to_tokens(token_id),
                "score": float(scores[token_id]),
                "probabilities": {
                    key: float(logits[key].softmax(dim=-1)[token_id]) for key in ("z0", "zp", "zm")
                },
            })
            for name in encoded:
                encoded[name]["input_ids"] = torch.cat(
                    [encoded[name]["input_ids"], torch.tensor([[token_id]], device=cfg.device)], dim=1
                )
                encoded[name]["attention_mask"] = torch.cat(
                    [encoded[name]["attention_mask"], torch.ones((1, 1), dtype=torch.long, device=cfg.device)], dim=1
                )
            if token_id == tokenizer.eos_token_id:
                break

    for step, item in enumerate(selected):
        for key in selected_probs:
            selected_probs[key].append(item["probabilities"][key])
    return {
        "generated_ids": generated_ids,
        "selected_tokens": selected,
        "topk": topk,
        "contrastive_topk": contrastive_topk,
        "gold_aliases": gold_aliases,
        "selected_token_probabilities": selected_probs,
        "full_logits": {key: np.asarray(value, dtype=np.float32) for key, value in full.items() if value},
    }


def answer_from_ids(tokenizer, ids: Iterable[int]) -> str:
    """Decode the complete generated continuation, preserving newlines."""
    return tokenizer.decode(list(ids), skip_special_tokens=True).strip()


def run(args: argparse.Namespace) -> None:
    try:
        import torch
        from transformers import AutoModelForCausalLM, AutoTokenizer
    except ImportError as exc:
        raise RuntimeError("Runtime dependencies are missing: install the pinned environment before running.") from exc
    if args.device.startswith("cuda") and not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable; refusing to run Qwen3-8B on CPU.")

    cfg = ExperimentConfig(
        model_name=args.model_name, dataset=args.dataset, alpha=args.alpha, sample_size=args.sample_size,
        seed=args.seed, top_k=args.top_k, max_new_tokens=args.max_new_tokens,
        device=args.device, dtype=args.dtype, max_input_tokens=args.max_input_tokens,
        save_full_logits=args.save_full_logits,
    )
    if cfg.model_name != ExperimentConfig.model_name:
        raise ValueError(f"Formal Experiment 1 requires model={ExperimentConfig.model_name}.")
    if cfg.dataset != "NQ":
        raise ValueError("This runner is fixed to dataset=NQ.")
    if cfg.sample_size != 300:
        raise ValueError("Formal Experiment 1 requires --sample-size 300.")
    if cfg.alpha != 1.0:
        raise ValueError("Formal Experiment 1 requires --alpha 1.0.")
    if cfg.save_full_logits != "all":
        raise ValueError("Formal Experiment 1 requires --save-full-logits all.")
    random.seed(cfg.seed)
    np.random.seed(cfg.seed)
    rows = load_rows(args.input_file)
    attach_counterfactual_contexts(rows)
    if cfg.sample_size <= 0:
        raise ValueError("sample-size must be positive")
    rng = random.Random(cfg.seed)
    for source_index, row in enumerate(rows):
        row["source_example_index"] = source_index
    selected_rows = rows if cfg.sample_size >= len(rows) else rng.sample(rows, cfg.sample_size)

    tokenizer = AutoTokenizer.from_pretrained(cfg.model_name)
    tokenizer.truncation_side = "left"
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(
        cfg.model_name, torch_dtype=_dtype(torch, cfg.dtype)
    ).to(cfg.device).eval()
    original_dtype = str(next(model.parameters()).dtype).replace("torch.", "")
    output_dir = Path(args.output_dir)
    trace_dir = output_dir / "traces"
    trace_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        method: {"samples": 0, "contains_answer": 0, "contains_answer_rate": 0.0,
                 "exact_match": 0, "exact_match_rate": 0.0}
        for method in METHODS
    }
    with (output_dir / "results.jsonl").open("w", encoding="utf-8") as out:
        for index, row in enumerate(selected_rows):
            streams = {
                "base": prompt(tokenizer, row["question"]),
                "relevant": prompt(tokenizer, row["question"], row["gold_context"]),
                "irrelevant": prompt(tokenizer, row["question"], row["negative_context"]),
            }
            record = {
                "index": index, "source_example_index": row["source_example_index"],
                "example_id": row.get("example_id"),
                "negative_example_index": row["negative_example_index"],
                "negative_example_id": rows[row["negative_example_index"]].get("example_id"),
                "dataset": cfg.dataset, "question": row["question"],
                "gold_answers": row["answers_list"], "canonical_answer": row["answers_list"][0],
                "gold_ctx": row["gold_context"], "c_plus": row["gold_context"],
                "c_minus": row["negative_context"],
                "c_minus_question": row["negative_question"], "alpha": cfg.alpha,
                "model": cfg.model_name, "original_dtype": original_dtype,
                "saved_dtype": "float32", "enable_thinking": False, "methods": {},
            }
            for method in METHODS:
                trace = generate_trace(model, tokenizer, streams, row["answers_list"], method, cfg, torch)
                answer = answer_from_ids(tokenizer, trace["generated_ids"])
                trace_path = trace_dir / f"{index:06d}-{method}.npz"
                arrays = {k: v for k, v in trace["full_logits"].items()}
                if arrays:
                    np.savez_compressed(trace_path, **arrays)
                trace.pop("full_logits")
                trace["trace_file"] = str(trace_path) if arrays else None
                trace["answer"] = answer
                trace["contains_answer"] = any(a.lower() in answer.lower() for a in row["answers_list"])
                trace["exact_match"] = any(a.lower() == answer.lower() for a in row["answers_list"])
                record["methods"][method] = trace
                summary[method]["samples"] += 1
                summary[method]["contains_answer"] += int(trace["contains_answer"])
                summary[method]["exact_match"] += int(trace["exact_match"])
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
    for method in METHODS:
        samples = summary[method]["samples"]
        if samples:
            summary[method]["contains_answer_rate"] = summary[method]["contains_answer"] / samples
            summary[method]["exact_match_rate"] = summary[method]["exact_match"] / samples
    (output_dir / "metrics_summary.json").write_text(
        json.dumps({
            "dataset": cfg.dataset,
            "model": cfg.model_name,
            "sample_size": len(selected_rows),
            "alpha": cfg.alpha,
            "methods": summary,
        }, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    run(parse_args())
