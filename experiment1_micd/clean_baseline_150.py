#!/usr/bin/env python3
"""Clean 150-example baseline with a shared short-answer prompt.

This runner is intentionally separate from the historical runners. It reuses
the validated three-stream trace implementation, but does not alter old
results or the formal 300-example configuration.
"""

import argparse
import csv
import json
import random
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any, Dict, Iterable, List, Sequence

from config import ExperimentConfig, METHODS
from run import (
    _dtype,
    answer_from_ids,
    attach_counterfactual_contexts,
    generate_trace,
    load_rows,
)

csv.field_size_limit(sys.maxsize)

DEFAULT_OUTPUT = "outputs/clean_baseline_150_20260921"
DEFAULT_SAMPLE_SEED = 20260921
DEFAULT_EXISTING_RESULTS = "outputs/stage2_random/results.jsonl"
STAGE2_DIRS = (
    "stage2_random",
    "stage2_fixed",
    "stage2_fixed_permutation",
    "stage2_most_distant",
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-file", default="dataset/nq_dev_shard00_gold_context.tsv")
    parser.add_argument("--model-name", default=ExperimentConfig.model_name)
    parser.add_argument("--output-dir", default=DEFAULT_OUTPUT)
    parser.add_argument("--sample-size", type=int, default=150)
    parser.add_argument("--sample-seed", type=int, default=DEFAULT_SAMPLE_SEED)
    parser.add_argument("--existing-results", default=DEFAULT_EXISTING_RESULTS)
    parser.add_argument(
        "--manifest",
        default=None,
        help="Reuse an existing deterministic sample_manifest.json instead of selecting new rows.",
    )
    parser.add_argument("--limit", type=int, default=None,
                        help="Run only the first N rows of the deterministic 150-row manifest.")
    parser.add_argument("--alpha", type=float, default=1.0)
    parser.add_argument("--top-k", type=int, default=10)
    parser.add_argument("--max-new-tokens", type=int, default=64)
    parser.add_argument("--max-input-tokens", type=int, default=2048)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--dtype", choices=("float32", "float16", "bfloat16"), default="bfloat16")
    parser.add_argument("--save-full-logits", choices=("all",), default="all")
    parser.add_argument("--judge", choices=("same_qwen3", "none"), default="same_qwen3")
    parser.add_argument("--judge-max-new-tokens", type=int, default=4)
    return parser.parse_args()


def load_source_indices(path: Path) -> List[int]:
    with path.open(encoding="utf-8") as handle:
        records = [json.loads(line) for line in handle]
    indices = [int(record["source_example_index"]) for record in records]
    if len(records) != 100 or len(set(indices)) != 100:
        raise ValueError(f"Expected 100 unique Stage 2 source indices in {path}, found {len(records)}")
    return indices


def select_indices(input_rows: Sequence[Dict[str, Any]], existing_results: Path, sample_size: int,
                   seed: int) -> Dict[str, Any]:
    if sample_size != 150:
        raise ValueError("This clean baseline is fixed to 150 examples.")
    existing_sets = []
    for directory in STAGE2_DIRS:
        stage2_root = existing_results.parent.parent
        path = stage2_root / directory / "results.jsonl"
        if not path.exists():
            raise FileNotFoundError(f"Missing validated Stage 2 result file: {path}")
        existing_sets.append(load_source_indices(path))
    if any(values != existing_sets[0] for values in existing_sets[1:]):
        raise ValueError("The four Stage 2 result directories do not use the same 100 source indices.")
    existing = existing_sets[0]
    candidates = sorted(set(range(len(input_rows))) - set(existing))
    if len(candidates) < sample_size - len(existing):
        raise ValueError("Not enough valid rows to extend the existing 100-example set to 150.")
    added = random.Random(seed).sample(candidates, sample_size - len(existing))
    selected = existing + added
    if len(selected) != sample_size or len(set(selected)) != sample_size:
        raise AssertionError("Deterministic 150-example selection is invalid.")
    return {
        "selection_seed": seed,
        "total_valid_examples": len(input_rows),
        "existing_stage2_count": len(existing),
        "existing_source_example_indices": existing,
        "new_source_example_indices": added,
        "source_example_indices": selected,
        "existing_example_ids": [input_rows[i].get("example_id") for i in existing],
        "new_example_ids": [input_rows[i].get("example_id") for i in added],
        "example_ids": [input_rows[i].get("example_id") for i in selected],
    }


def short_answer_prompt(tokenizer, question: str, context: str | None = None) -> str:
    instruction = (
        "Answer the question using the provided context when available.\n"
        "Output only the final answer.\n"
        "Do not provide reasoning or explanation.\n"
        "Be concise, but include all necessary information.\n"
        "For list questions, include all requested items.\n"
        "Do not begin with \"The answer is\"."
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


def normalize(text: str) -> str:
    value = str(text).lower().strip()
    value = "".join(" " if char.isspace() else char for char in value)
    value = "".join(char for char in value if not unicodedata.category(char).startswith("P"))
    return re.sub(r"\s+", " ", value).strip()


def exact_match(prediction: str, aliases: Sequence[str]) -> bool:
    value = normalize(prediction)
    return any(value == normalize(alias) for alias in aliases)


def contains_answer(prediction: str, aliases: Sequence[str]) -> bool:
    value = str(prediction).lower()
    return any(str(alias).lower() in value for alias in aliases)


def token_f1(prediction: str, aliases: Sequence[str]) -> float:
    prediction_tokens = normalize(prediction).split()
    if not prediction_tokens:
        return 1.0 if any(not normalize(alias).split() for alias in aliases) else 0.0
    best = 0.0
    for alias in aliases:
        gold_tokens = normalize(alias).split()
        if not gold_tokens:
            continue
        common = 0
        remaining = list(gold_tokens)
        for token in prediction_tokens:
            if token in remaining:
                common += 1
                remaining.remove(token)
        if common == 0:
            score = 0.0
        else:
            precision = common / len(prediction_tokens)
            recall = common / len(gold_tokens)
            score = 2 * precision * recall / (precision + recall)
        best = max(best, score)
    return best


def evaluate_answer(answer: str, aliases: Sequence[str]) -> Dict[str, Any]:
    return {
        "normalized_answer": normalize(answer),
        "exact_match": exact_match(answer, aliases),
        "f1": token_f1(answer, aliases),
        "contains_answer": contains_answer(answer, aliases),
    }


def judge_prompt(tokenizer, question: str, aliases: Sequence[str], prediction: str) -> str:
    content = (
        "Judge whether the candidate answer correctly answers the question.\n"
        "Use the reference answer aliases as the correctness reference.\n"
        "Accept a semantically equivalent answer, but reject explanations that do not give the answer.\n"
        "Output exactly YES or NO and nothing else.\n\n"
        f"Question: {question}\n"
        f"Reference answer aliases: {json.dumps(list(aliases), ensure_ascii=False)}\n"
        f"Candidate answer: {prediction}"
    )
    return tokenizer.apply_chat_template(
        [{"role": "user", "content": content}],
        tokenize=False,
        add_generation_prompt=True,
        enable_thinking=False,
    )


def run_judge(model, tokenizer, torch, question: str, aliases: Sequence[str], prediction: str,
              device: str, max_new_tokens: int) -> Dict[str, Any]:
    text = judge_prompt(tokenizer, question, aliases, prediction)
    encoded = tokenizer(text, return_tensors="pt", add_special_tokens=False,
                        truncation=True, max_length=2048)
    encoded = {key: value.to(device) for key, value in encoded.items()}
    with torch.inference_mode():
        output = model.generate(**encoded, do_sample=False, max_new_tokens=max_new_tokens,
                                temperature=1.0, top_p=1.0, top_k=50,
                                eos_token_id=tokenizer.eos_token_id,
                                pad_token_id=tokenizer.pad_token_id)
    continuation = output[0, encoded["input_ids"].shape[1]:]
    raw = tokenizer.decode(continuation, skip_special_tokens=True).strip()
    normalized = re.sub(r"[^A-Z]", "", raw.upper())
    if normalized.startswith("YES"):
        parsed = True
    elif normalized.startswith("NO"):
        parsed = False
    else:
        parsed = None
    return {"model": "same_qwen3_8b", "raw": raw, "correct": parsed, "status": "parsed" if parsed is not None else "unparsed"}


def termination_info(trace: Dict[str, Any], tokenizer, max_new_tokens: int) -> Dict[str, Any]:
    ids = list(trace["generated_ids"])
    eos_id = tokenizer.eos_token_id
    ended_with_eos = bool(ids and eos_id is not None and ids[-1] == eos_id)
    return {
        "generation_length": len(ids),
        "eos_terminated": ended_with_eos,
        "length_truncated": len(ids) >= max_new_tokens and not ended_with_eos,
        "termination_reason": "eos" if ended_with_eos else ("max_new_tokens" if len(ids) >= max_new_tokens else "unknown"),
    }


def load_existing_manifest(path: Path, input_rows: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    """Load and validate a previously generated deterministic sample manifest."""
    manifest = json.loads(path.read_text(encoding="utf-8"))
    indices = [int(value) for value in manifest.get("source_example_indices", [])]
    if len(indices) != 150 or len(set(indices)) != 150:
        raise ValueError(f"Expected 150 unique source indices in manifest: {path}")
    if any(index < 0 or index >= len(input_rows) for index in indices):
        raise ValueError(f"Manifest contains an out-of-range source index: {path}")
    expected_ids = [input_rows[index].get("example_id") for index in indices]
    if manifest.get("example_ids") != expected_ids:
        raise ValueError("Manifest example_ids do not match the current input TSV")
    return manifest


def summarize(records: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    summary = {}
    for method in METHODS:
        rows = [record["methods"][method] for record in records]
        def count(key):
            return sum(bool(row.get(key)) for row in rows)
        summary[method] = {
            "samples": len(rows),
            "exact_match": count("exact_match"),
            "exact_match_rate": count("exact_match") / len(rows) if rows else 0.0,
            "contains_answer": count("contains_answer"),
            "contains_answer_rate": count("contains_answer") / len(rows) if rows else 0.0,
            "f1_mean": sum(float(row.get("f1", 0.0)) for row in rows) / len(rows) if rows else 0.0,
            "eos_terminated": count("eos_terminated"),
            "length_truncated": count("length_truncated"),
            "judge_parsed": sum(row.get("judge", {}).get("correct") is not None for row in rows),
            "judge_correct": sum(row.get("judge", {}).get("correct") is True for row in rows),
        }
    return summary


def write_summary(path: Path, metadata: Dict[str, Any], summary: Dict[str, Any]) -> None:
    lines = [
        "# Clean 150-example baseline",
        "",
        "This run uses the same NQ dataset, c+ construction, c- construction, model, and four decoding methods as the existing baseline. The user instruction is the short-answer prompt shared by all four methods.",
        "",
        "## Configuration",
        "",
        f"- Model: `{metadata['model']}`",
        f"- Dataset: `{metadata['dataset']}`",
        f"- Samples: `{metadata['sample_size']}`",
        f"- Alpha: `{metadata['alpha']}`",
        f"- max_new_tokens: `{metadata['max_new_tokens']}`",
        f"- Judge: `{metadata['judge_model']}`",
        "",
        "## Results",
        "",
        "| Method | N | EM | F1 mean | Contains | EOS | Length truncated | Judge YES |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for method in METHODS:
        row = summary[method]
        lines.append(f"| {method} | {row['samples']} | {row['exact_match']} ({row['exact_match_rate']:.3f}) | {row['f1_mean']:.3f} | {row['contains_answer']} | {row['eos_terminated']} | {row['length_truncated']} | {row['judge_correct']} / {row['judge_parsed']} |")
    lines += [
        "",
        "## Evaluation notes",
        "",
        "EM uses lowercase, whitespace, and punctuation normalization against any NQ alias. F1 is token-overlap F1 over the same normalized text. Contains-answer is the historical case-insensitive substring rule. The judge is the same local Qwen3-8B checkpoint used for generation, so it is an auxiliary, non-independent signal rather than an independent human-quality evaluation.",
        "",
        "`length_truncated` means the generation reached `max_new_tokens` without ending in EOS. This is recorded separately from answer correctness.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run(args: argparse.Namespace) -> None:
    if args.model_name != ExperimentConfig.model_name:
        raise ValueError("This baseline is fixed to the configured local Qwen3-8B model.")
    if args.alpha != 1.0 or args.save_full_logits != "all":
        raise ValueError("This baseline is fixed to alpha=1.0 and save-full-logits=all.")
    if args.device.startswith("cuda"):
        import torch
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA is unavailable; refusing to run Qwen3-8B.")
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    input_path = Path(args.input_file)
    output_dir = Path(args.output_dir)
    if output_dir.exists() and any(output_dir.iterdir()):
        raise FileExistsError(f"Refusing to overwrite non-empty output directory: {output_dir}")
    output_dir.mkdir(parents=True, exist_ok=True)
    rows = load_rows(str(input_path))
    attach_counterfactual_contexts(rows)
    for index, row in enumerate(rows):
        row["source_example_index"] = index
    if args.manifest is not None:
        if args.sample_size != 150:
            raise ValueError("--manifest reuse requires --sample-size 150.")
        selection = load_existing_manifest(Path(args.manifest), rows)
    else:
        selection = select_indices(rows, Path(args.existing_results), args.sample_size, args.sample_seed)
    (output_dir / "sample_manifest.json").write_text(json.dumps(selection, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    selected_indices = selection["source_example_indices"][:args.limit] if args.limit is not None else selection["source_example_indices"]
    if not selected_indices:
        raise ValueError("No samples selected.")

    tokenizer = AutoTokenizer.from_pretrained(args.model_name, local_files_only=True)
    tokenizer.truncation_side = "left"
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(
        args.model_name, torch_dtype=_dtype(torch, args.dtype), local_files_only=True
    ).to(args.device).eval()
    original_dtype = str(next(model.parameters()).dtype).replace("torch.", "")
    trace_dir = output_dir / "traces"
    trace_dir.mkdir(parents=True, exist_ok=True)
    metadata = {
        "model": args.model_name, "dataset": "NQ", "sample_size": len(selected_indices),
        "manifest_sample_size": args.sample_size, "selection_seed": args.sample_seed,
        "alpha": args.alpha, "top_k": args.top_k, "max_new_tokens": args.max_new_tokens,
        "max_input_tokens": args.max_input_tokens, "dtype": args.dtype,
        "original_dtype": original_dtype, "saved_dtype": "float32",
        "enable_thinking": False, "greedy": True, "temperature": 0,
        "c_plus": "current row gold_ctx", "c_minus": "first valid different question/context from full 597-row pool",
        "judge_model": "same local Qwen3-8B checkpoint" if args.judge == "same_qwen3" else None,
        "judge_independent": False if args.judge == "same_qwen3" else None,
        "methods": list(METHODS),
    }
    (output_dir / "metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    records = []
    results_path = output_dir / "results.jsonl"
    with results_path.open("w", encoding="utf-8") as handle:
        for output_index, source_index in enumerate(selected_indices):
            row = rows[source_index]
            streams = {
                "base": short_answer_prompt(tokenizer, row["question"]),
                "relevant": short_answer_prompt(tokenizer, row["question"], row["gold_context"]),
                "irrelevant": short_answer_prompt(tokenizer, row["question"], row["negative_context"]),
            }
            record = {
                "index": output_index, "source_example_index": source_index,
                "example_id": row.get("example_id"), "negative_example_index": row["negative_example_index"],
                "negative_example_id": rows[row["negative_example_index"]].get("example_id"),
                "dataset": "NQ", "question": row["question"], "gold_answers": row["answers_list"],
                "canonical_answer": row["answers_list"][0], "gold_ctx": row["gold_context"],
                "c_plus": row["gold_context"], "c_minus": row["negative_context"],
                "c_minus_question": row["negative_question"], "alpha": args.alpha,
                "model": args.model_name, "original_dtype": original_dtype, "saved_dtype": "float32",
                "enable_thinking": False, "prompt_type": "short_answer_shared", "methods": {},
            }
            for method in METHODS:
                trace = generate_trace(model, tokenizer, streams, row["answers_list"], method,
                                       ExperimentConfig(model_name=args.model_name, dataset="NQ", alpha=args.alpha,
                                                       sample_size=len(selected_indices), seed=args.sample_seed,
                                                       top_k=args.top_k, max_new_tokens=args.max_new_tokens,
                                                       device=args.device, dtype=args.dtype,
                                                       max_input_tokens=args.max_input_tokens, save_full_logits="all"), torch)
                answer = answer_from_ids(tokenizer, trace["generated_ids"])
                metrics = evaluate_answer(answer, row["answers_list"])
                termination = termination_info(trace, tokenizer, args.max_new_tokens)
                trace_path = trace_dir / f"{output_index:06d}-{method}.npz"
                import numpy as np
                np.savez_compressed(trace_path, **trace["full_logits"])
                trace.pop("full_logits")
                trace["trace_file"] = str(trace_path)
                trace["answer"] = answer
                trace.update(metrics)
                trace.update(termination)
                if args.judge == "same_qwen3":
                    trace["judge"] = run_judge(model, tokenizer, torch, row["question"], row["answers_list"], answer,
                                                  args.device, args.judge_max_new_tokens)
                else:
                    trace["judge"] = {"status": "not_run", "correct": None}
                record["methods"][method] = trace
            handle.write(json.dumps(record, ensure_ascii=False) + "\n")
            handle.flush()
            records.append(record)
            print(json.dumps({"completed": output_index + 1, "total": len(selected_indices),
                              "source_example_index": source_index, "example_id": row.get("example_id")}, ensure_ascii=False), flush=True)

    result_summary = summarize(records)
    (output_dir / "metrics_summary.json").write_text(json.dumps({"metadata": metadata, "methods": result_summary}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    write_summary(output_dir / "summary.md", metadata, result_summary)
    print(json.dumps({"output_dir": str(output_dir), "sample_size": len(records), "methods": result_summary}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    run(parse_args())
