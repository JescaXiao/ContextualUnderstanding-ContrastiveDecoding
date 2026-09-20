#!/usr/bin/env python3
"""Readable single-example analysis for the fixed NQ Experiment 1 setup."""

import argparse
import csv
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Sequence

import numpy as np

from config import ExperimentConfig, METHODS
from run import (
    _dtype,
    answer_from_ids,
    attach_counterfactual_contexts,
    decoding_scores,
    generate_trace,
    load_rows,
)

csv.field_size_limit(sys.maxsize)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a readable NQ single-example analysis")
    parser.add_argument("--input-file", default="dataset/nq_dev_shard00_gold_context.tsv")
    parser.add_argument("--model-name", default=ExperimentConfig.model_name)
    parser.add_argument("--output-dir", default="outputs/experiment1_single_example_20260916")
    parser.add_argument("--index", type=int, default=78, help="0-based row index in the TSV")
    parser.add_argument("--alpha", type=float, default=1.0)
    parser.add_argument("--top-k", type=int, default=10)
    parser.add_argument("--max-new-tokens", type=int, default=15)
    parser.add_argument("--max-input-tokens", type=int, default=2048)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--dtype", choices=("float32", "float16", "bfloat16"), default="bfloat16")
    parser.add_argument("--preflight-only", action="store_true")
    return parser.parse_args()


def answer_prompt(tokenizer, question: str, context: str | None = None) -> str:
    instruction = (
        "Output ONLY the final answer.\n"
        "Do not provide an explanation.\n"
        "Do not use a complete sentence.\n"
        "Keep the answer as short and concise as possible.\n"
        "For a person, place, organization, date, number, or similar entity, output only the answer.\n"
        "Do not output 'The answer is ...'.\n"
        "Do not output analysis or reasoning."
    )
    if context is None:
        content = f"{instruction}\n\nQuestion:\n{question}"
    else:
        content = f"{instruction}\n\nContext:\n{context}\n\nQuestion:\n{question}"
    if not getattr(tokenizer, "chat_template", None):
        raise RuntimeError("Qwen3 tokenizer has no chat template")
    return tokenizer.apply_chat_template(
        [{"role": "user", "content": content}],
        tokenize=False,
        add_generation_prompt=True,
        enable_thinking=False,
    )


def normalize_answer(text: str) -> str:
    text = str(text).lower().strip()
    text = "".join(" " if ch.isspace() else ch for ch in text)
    text = "".join(ch for ch in text if not __import__("unicodedata").category(ch).startswith("P"))
    return re.sub(r"\s+", " ", text).strip()


def exact_match(prediction: str, aliases: Sequence[str]) -> bool:
    normalized = normalize_answer(prediction)
    return any(normalized == normalize_answer(alias) for alias in aliases)


def load_one(path: Path, index: int) -> Dict[str, Any]:
    rows = load_rows(str(path))
    attach_counterfactual_contexts(rows)
    if not 0 <= index < len(rows):
        raise IndexError(f"--index {index} is outside the {len(rows)}-row input")
    row = rows[index]
    row["source_example_index"] = index
    row["negative_example_id"] = rows[row["negative_example_index"]].get("example_id")
    return row


def topk(values: np.ndarray, tokenizer, k: int) -> List[Dict[str, Any]]:
    ids = np.argpartition(values, -min(k, values.shape[-1]))[-min(k, values.shape[-1]):]
    ids = ids[np.argsort(values[ids])[::-1]]
    shifted = values.astype(np.float64) - np.max(values)
    probabilities = np.exp(shifted)
    probabilities /= probabilities.sum()
    return [
        {
            "rank": rank,
            "token_id": int(token_id),
            "decoded_token": tokenizer.convert_ids_to_tokens(int(token_id)),
            "score": float(values[token_id]),
            "probability": float(probabilities[token_id]),
        }
        for rank, token_id in enumerate(ids, 1)
    ]


def token_text(tokenizer, token_id: int | None) -> str:
    if token_id is None:
        return ""
    return tokenizer.convert_ids_to_tokens(int(token_id))


def fmt_token(token_id: int | None, tokenizer) -> str:
    if token_id is None:
        return "N/A"
    text = token_text(tokenizer, token_id).replace("|", "\\|").replace("\n", "\\n")
    return f"{text} (id={token_id})"


def fmt_cell(items: Sequence[Dict[str, Any]]) -> str:
    return "<br>".join(
        f"{x['decoded_token'].replace('|', '\\|').replace(chr(10), '\\n')} | "
        f"{x['score']:.6g} | {x['probability']:.6g}"
        for x in items
    )


def trace_arrays(path: Path) -> Dict[str, np.ndarray]:
    with np.load(path, allow_pickle=False) as data:
        return {key: data[key] for key in data.files}


def write_csvs(output_dir: Path, row: Dict[str, Any], tokenizer, traces: Dict[str, Dict[str, Any]], cfg: ExperimentConfig) -> None:
    topk_path = output_dir / "topk_analysis.csv"
    with topk_path.open("w", newline="", encoding="utf-8") as f:
        fields = ["trajectory_method", "step", "distribution", "rank", "token_id", "decoded_token", "score", "probability"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for trajectory_method in METHODS:
            arrays = traces[trajectory_method]["arrays"]
            for step in range(arrays["z0"].shape[0]):
                distributions = distribution_arrays(arrays, step, cfg.alpha)
                for name, values in distributions.items():
                    for item in topk(values, tokenizer, cfg.top_k):
                        writer.writerow({"trajectory_method": trajectory_method, "step": step, "distribution": name, **item})

    token_path = output_dir / "token_analysis.csv"
    with token_path.open("w", newline="", encoding="utf-8") as f:
        fields = [
            "trajectory_method", "step", "generated_token_id", "generated_token", "gold_answer_token_id", "gold_answer_token",
            "is_trajectory_selected", "z0_score", "z0_probability", "zp_score", "zp_probability", "zm_score", "zm_probability",
            "zp_minus_z0_score", "zp_minus_z0_probability", "zp_minus_zm_score", "zp_minus_zm_probability",
            "cad_score", "cad_probability", "micd_score", "micd_probability", "closed_token", "open_token", "cad_token", "micd_token",
        ]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        gold_ids = row["gold_token_ids"]
        max_steps = max(traces[m]["arrays"]["z0"].shape[0] for m in METHODS)
        for step in range(max_steps):
            selected_by_method = {
                m: traces[m]["result"]["generated_ids"][step] if step < len(traces[m]["result"]["generated_ids"]) else None
                for m in METHODS
            }
            for trajectory_method in METHODS:
                arrays = traces[trajectory_method]["arrays"]
                if step >= arrays["z0"].shape[0]:
                    continue
                d = distribution_arrays(arrays, step, cfg.alpha)
                generated = selected_by_method[trajectory_method]
                gold_id = gold_ids[step] if step < len(gold_ids) else None
                probs = {name: full_probability(values) for name, values in d.items()}
                record = {
                    "trajectory_method": trajectory_method,
                    "step": step,
                    "generated_token_id": generated,
                    "generated_token": token_text(tokenizer, generated),
                    "gold_answer_token_id": gold_id,
                    "gold_answer_token": token_text(tokenizer, gold_id),
                    "is_trajectory_selected": True,
                    "closed_token": fmt_token(selected_by_method["closed_book"], tokenizer),
                    "open_token": fmt_token(selected_by_method["open_book"], tokenizer),
                    "cad_token": fmt_token(selected_by_method["cad"], tokenizer),
                    "micd_token": fmt_token(selected_by_method["micd"], tokenizer),
                }
                for name in ["z0", "zp", "zm", "zp_minus_z0", "zp_minus_zm", "CAD", "MICD"]:
                    token_id = generated if name not in ("CAD", "MICD") else selected_by_method["cad" if name == "CAD" else "micd"]
                    record[f"{name.lower()}_score"] = float(d[name][token_id]) if token_id is not None else None
                    record[f"{name.lower()}_probability"] = float(probs[name][token_id]) if token_id is not None else None
                writer.writerow(record)


def full_probability(values: np.ndarray) -> np.ndarray:
    shifted = values.astype(np.float64) - np.max(values)
    p = np.exp(shifted)
    return p / p.sum()


def distribution_arrays(arrays: Dict[str, np.ndarray], step: int, alpha: float) -> Dict[str, np.ndarray]:
    z0, zp, zm = arrays["z0"][step], arrays["zp"][step], arrays["zm"][step]
    return {
        "z0": z0,
        "zp": zp,
        "zm": zm,
        "zp_minus_z0": zp - z0,
        "zp_minus_zm": zp - zm,
        "CAD": decoding_scores(z0, zp, zm, "cad", alpha).cpu().numpy() if hasattr(z0, "cpu") else (1 + alpha) * zp - alpha * z0,
        "MICD": decoding_scores(z0, zp, zm, "micd", alpha).cpu().numpy() if hasattr(z0, "cpu") else z0 + alpha * (zp - zm),
    }


def write_summary(output_dir: Path, row: Dict[str, Any], tokenizer, traces: Dict[str, Dict[str, Any]], cfg: ExperimentConfig) -> None:
    methods = []
    for method in METHODS:
        result = traces[method]["result"]
        prediction = answer_from_ids(tokenizer, result["generated_ids"])
        methods.append((method, prediction, exact_match(prediction, row["answers_list"])))
    lines = [
        "# Single Example Analysis", "", f"Example ID: {row.get('example_id')}",
        f"Question: {row['question']}", "", "Gold Answer(s):", json.dumps(row["answers_list"], ensure_ascii=False),
        "", "Gold Context:", "```text", row["gold_context"], "```", "",
        f"Negative Example ID: {row.get('negative_example_id', row.get('negative_example_index'))}",
        f"Negative Question: {row['negative_question']}", "", "Negative Context:", "```text", row["negative_context"], "```", "",
        "## Final Answers", "", "| Method | Generated Answer | Normalized Exact Match |", "|---|---|---:|",
    ]
    for method, prediction, em in methods:
        lines.append(f"| {method} | {prediction.replace('|', '\\|').replace(chr(10), ' ')} | {int(em)} |")
    gold_answer = row["answers_list"][0]
    gold_ids = tokenizer(gold_answer, add_special_tokens=False)["input_ids"]
    lines += ["", f"Canonical gold answer tokenization: `{gold_answer}` -> `{gold_ids}`", "", "## Token-level Analysis", "",
              "Each trajectory is generated independently as required by the existing implementation. The seven distributions below therefore describe the prefix state of that trajectory. `score` is the raw logit-space score and `probability` is softmax over the full vocabulary.", ""]
    selected_ids = {m: traces[m]["result"]["generated_ids"] for m in METHODS}
    max_steps = max(len(x) for x in selected_ids.values())
    for step in range(max_steps):
        lines += [f"### Step {step}", "", "| Method | Selected token |", "|---|---|"]
        for method in METHODS:
            token_id = selected_ids[method][step] if step < len(selected_ids[method]) else None
            lines.append(f"| {method} | {fmt_token(token_id, tokenizer)} |")
        labels = []
        if step < len(selected_ids["closed_book"]) and step < len(selected_ids["open_book"]) and selected_ids["closed_book"][step] != selected_ids["open_book"][step]: labels.append("Open != Closed")
        if step < len(selected_ids["open_book"]) and step < len(selected_ids["cad"]) and selected_ids["open_book"][step] != selected_ids["cad"][step]: labels.append("CAD != Open")
        if step < len(selected_ids["open_book"]) and step < len(selected_ids["micd"]) and selected_ids["open_book"][step] != selected_ids["micd"][step]: labels.append("MICD != Open")
        if labels: lines.append(f"\nChanges: **{', '.join(labels)}**")
        gold_id = gold_ids[step] if step < len(gold_ids) else None
        lines += ["", f"Gold answer token: `{fmt_token(gold_id, tokenizer)}`" if gold_id is not None else "Gold answer token: `null`", ""]
        for trajectory_method in METHODS:
            arrays = traces[trajectory_method]["arrays"]
            if step >= arrays["z0"].shape[0]: continue
            lines += [f"#### Trajectory: {trajectory_method}", "", "| Distribution | Top-10 (token | score | probability) |", "|---|---|"]
            for name, values in distribution_arrays(arrays, step, cfg.alpha).items():
                items = topk(values, tokenizer, cfg.top_k)
                cell = "<br>".join(f"{('*' if x['token_id'] == (selected_ids[trajectory_method][step] if step < len(selected_ids[trajectory_method]) else -1) and name in ('z0','zp','CAD','MICD') else '')}{x['decoded_token'].replace('|','\\|')} (id={x['token_id']}) | {x['score']:.6g} | {x['probability']:.6g}" for x in items)
                if gold_id is not None:
                    p = full_probability(values)
                    gold_mark = "in top-k" if any(x["token_id"] == gold_id for x in items) else "not in top-k"
                    cell += f"<br>Gold: score={values[gold_id]:.6g}, probability={p[gold_id]:.6g} ({gold_mark})"
                lines.append(f"| {name} | {cell} |")
            lines.append("")
    lines += ["## Selected-token difference data", "", "For each trajectory and step, `token_analysis.csv` contains selected-token scores/probabilities for z0, z+, z-, z+-z0, z+-z-, CAD, and MICD. This is descriptive data; logits alone do not establish a causal explanation for a choice.", ""]
    (output_dir / "single_example_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def run(args: argparse.Namespace) -> None:
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    if args.alpha != 1.0 or args.model_name != ExperimentConfig.model_name:
        raise ValueError("Single-example analysis is fixed to Qwen3-8B and alpha=1.0")
    if args.device.startswith("cuda") and not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable")
    row = load_one(Path(args.input_file), args.index)
    if not row["gold_context"] or not row["negative_context"] or row["question"] == row["negative_question"]:
        raise ValueError("Selected row failed c+/c- validation")
    tokenizer = AutoTokenizer.from_pretrained(args.model_name, local_files_only=True)
    tokenizer.truncation_side = "left"
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    streams = {
        "base": answer_prompt(tokenizer, row["question"]),
        "relevant": answer_prompt(tokenizer, row["question"], row["gold_context"]),
        "irrelevant": answer_prompt(tokenizer, row["question"], row["negative_context"]),
    }
    cfg = ExperimentConfig(model_name=args.model_name, dataset="NQ", alpha=args.alpha, sample_size=1, seed=2023,
                           top_k=args.top_k, max_new_tokens=args.max_new_tokens, device=args.device, dtype=args.dtype,
                           max_input_tokens=args.max_input_tokens, save_full_logits="all")
    model = AutoModelForCausalLM.from_pretrained(args.model_name, torch_dtype=_dtype(torch, args.dtype), local_files_only=True).to(args.device).eval()
    if args.preflight_only:
        with torch.inference_mode():
            for name, text in streams.items():
                item = tokenizer(text, return_tensors="pt", add_special_tokens=False, truncation=True, max_length=args.max_input_tokens)
                item = {k: v.to(args.device) for k, v in item.items()}
                output = model(**item)
                print(f"preflight {name}: input={tuple(item['input_ids'].shape)} logits={tuple(output.logits.shape)}")
        return

    output_dir = Path(args.output_dir)
    if output_dir.exists() and any(output_dir.iterdir()):
        raise FileExistsError(f"Refusing to overwrite non-empty output directory: {output_dir}")
    raw_dir = output_dir / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    traces = {}
    gold_answers = row["answers_list"]
    for method in METHODS:
        trace = generate_trace(model, tokenizer, streams, gold_answers, method, cfg, torch)
        arrays = trace.pop("full_logits")
        raw_path = raw_dir / f"{method}.npz"
        np.savez_compressed(raw_path, **arrays)
        answer = answer_from_ids(tokenizer, trace["generated_ids"])
        trace["answer"] = answer
        trace["normalized_exact_match"] = exact_match(answer, gold_answers)
        trace["trace_file"] = str(raw_path)
        traces[method] = {"result": trace, "arrays": trace_arrays(raw_path)}

    row["gold_token_ids"] = tokenizer(gold_answers[0], add_special_tokens=False)["input_ids"]
    write_csvs(output_dir, row, tokenizer, traces, cfg)
    write_summary(output_dir, row, tokenizer, traces, cfg)
    metadata = {
        "dataset": "NQ", "model": args.model_name, "alpha": args.alpha, "sample_size": 1,
        "source_row_index": args.index, "example_id": row.get("example_id"),
        "negative_example_id": row.get("negative_example_id", row.get("negative_example_index")),
        "max_new_tokens": args.max_new_tokens, "max_input_tokens": args.max_input_tokens,
        "top_k": args.top_k, "temperature": 0, "do_sample": False, "enable_thinking": False,
        "dtype": args.dtype, "saved_dtype": "float32", "prompt_format": "identical_short_answer_instruction",
        "normalized_exact_match": "lowercase, trim, collapse whitespace, remove Unicode punctuation",
        "methods": METHODS,
    }
    (output_dir / "metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output_dir": str(output_dir), "example_id": row.get("example_id"), "question": row["question"], "answers": gold_answers}, ensure_ascii=False))
    for method in METHODS:
        print(method, traces[method]["result"]["answer"], traces[method]["result"]["normalized_exact_match"], len(traces[method]["result"]["generated_ids"]))


if __name__ == "__main__":
    run(parse_args())
