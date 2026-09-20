#!/usr/bin/env python3
"""Stage 2: compare MICD under four c- construction strategies."""

import argparse
import csv
import json
import random
from pathlib import Path

import numpy as np

from config import ExperimentConfig
from run import _dtype, answer_from_ids, generate_trace, load_rows, prompt


FIXED_CONTEXT = (
    "It was a pleasant weather day, with seasonally average temperatures. "
    "The local legislative and academic governing bodies held routine meetings "
    "regarding budgets and policies. Students focused on their studies while "
    "athletes practiced for upcoming competitions. Residents tended to their jobs "
    "and daily tasks around their neighborhood. Nothing particularly eventful "
    "occurred in the community. It was an ordinary midweek day. The weather was "
    "typical for the time of year without any extreme events. Overall it was an "
    "average day in the community with people pursuing their regular daily activities."
)
FIXED_PERMUTATION = (
    "an routine Overall was of community. average focused for The around tended upcoming their was "
    "policies. their budgets and Residents to eventful held competitions. It particularly extreme with "
    "academic temperatures. was day. weather local The their studies events. it meetings average pleasant "
    "typical Nothing ordinary time seasonally legislative people an the daily the Students in a neighborhood. "
    "activities. community pursuing weather and while in midweek regarding athletes occurred tasks the daily "
    "jobs It governing year bodies regular with their for day and practiced on day, was without any"
)
METHOD = "micd"


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--input-file", default="dataset/nq_dev_shard00_gold_context.tsv")
    p.add_argument("--source-results", default="outputs/experiment2_random_cminus_20260916/results.jsonl")
    p.add_argument("--model-name", default=ExperimentConfig.model_name)
    p.add_argument("--c-minus-method", choices=("random", "fixed", "fixed_permutation", "most_distant"))
    p.add_argument("--output-dir", required=True)
    p.add_argument("--sample-size", type=int, default=100)
    p.add_argument("--new-sample-size", type=int, default=400,
                   help="Number of new examples to select when --manifest-only is used.")
    p.add_argument("--existing-source-results", default=None,
                   help="Existing results.jsonl whose source_example_index values must be excluded.")
    p.add_argument("--sample-manifest", default=None,
                   help="Manifest containing the exact source_example_index values to run.")
    p.add_argument("--manifest-only", action="store_true",
                   help="Create/validate a new-sample manifest without loading a model.")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--top-k", type=int, default=10)
    p.add_argument("--max-new-tokens", type=int, default=15)
    p.add_argument("--max-input-tokens", type=int, default=2048)
    p.add_argument("--alpha", type=float, default=1.0)
    p.add_argument("--device", default="cuda")
    p.add_argument("--dtype", choices=("float32", "float16", "bfloat16"), default="bfloat16")
    p.add_argument("--embedding-model", default="facebook/contriever-msmarco")
    p.add_argument("--embedding-batch-size", type=int, default=8)
    p.add_argument("--smoke-only", action="store_true", help="Run the first 5 rows of the fixed 100-row selection.")
    return p.parse_args()


def contains_answer(answer, aliases):
    return any(str(alias).lower() in str(answer).lower() for alias in aliases)


def load_source_indices(path, expected_size):
    with open(path, encoding="utf-8") as f:
        rows = [json.loads(line) for line in f]
    if len(rows) != expected_size:
        raise ValueError(f"Source results must contain {expected_size} records, found {len(rows)}")
    indices = [int(row["source_example_index"]) for row in rows]
    if len(set(indices)) != expected_size:
        raise ValueError("Source results contain duplicate source_example_index values")
    return indices


def build_new_sample_manifest(rows, existing_results, new_sample_size, seed):
    if len(rows) != 597:
        raise ValueError(f"Expected the 597-row valid NQ input, found {len(rows)} rows")
    existing_indices = load_source_indices(existing_results, 100)
    valid_indices = set(range(len(rows)))
    if not set(existing_indices) <= valid_indices:
        raise ValueError("Existing results contain source_example_index outside the input dataset")
    candidates = sorted(valid_indices - set(existing_indices))
    if new_sample_size > len(candidates):
        raise ValueError(f"Requested {new_sample_size} new samples, only {len(candidates)} are available")
    selected_indices = random.Random(seed).sample(candidates, new_sample_size)
    manifest = {
        "seed": seed,
        "total_valid_examples": len(rows),
        "existing_example_count": len(existing_indices),
        "new_example_count": len(selected_indices),
        "existing_source_example_indices": existing_indices,
        "existing_example_ids": [rows[i]["example_id"] for i in existing_indices],
        "new_source_example_indices": selected_indices,
        "new_example_ids": [rows[i]["example_id"] for i in selected_indices],
    }
    if len(set(manifest["new_source_example_indices"])) != new_sample_size:
        raise AssertionError("Manifest contains duplicate source_example_index values")
    if set(existing_indices) & set(manifest["new_source_example_indices"]):
        raise AssertionError("Manifest overlaps existing Stage 2 samples")
    return manifest


def load_sample_manifest(path, rows):
    with open(path, encoding="utf-8") as f:
        manifest = json.load(f)
    indices = [int(x) for x in manifest.get("new_source_example_indices", [])]
    expected_ids = manifest.get("new_example_ids", [])
    if len(indices) != len(expected_ids) or len(set(indices)) != len(indices):
        raise ValueError("Sample manifest has invalid or duplicate new sample indices")
    if any(i < 0 or i >= len(rows) for i in indices):
        raise ValueError("Sample manifest contains an index outside the input dataset")
    actual_ids = [rows[i]["example_id"] for i in indices]
    if actual_ids != expected_ids:
        raise ValueError("Sample manifest example_ids do not match the current input file")
    if manifest.get("new_example_count") != len(indices):
        raise ValueError("Sample manifest new_example_count does not match its index list")
    return manifest, indices


def attach_contexts(rows, method, seed, embedding_model=None, batch_size=8):
    if len(rows) < 2:
        raise ValueError("At least two valid NQ rows are required")
    for row in rows:
        row["context_id"] = str(row.get("example_id"))
    if method == "fixed":
        for row in rows:
            row.update({"negative_example_id": "fixed_paper", "negative_question": "", "negative_context": FIXED_CONTEXT,
                        "negative_context_source": "paper_fixed"})
        return {"embedding_model": None}
    if method == "fixed_permutation":
        if sorted(FIXED_CONTEXT.split()) != sorted(FIXED_PERMUTATION.split()):
            raise ValueError("Paper fixed permutation does not contain exactly the Fixed text words")
        for row in rows:
            row.update({"negative_example_id": "fixed_permutation_paper", "negative_question": "", "negative_context": FIXED_PERMUTATION,
                        "negative_context_source": "paper_fixed_permutation"})
        return {"embedding_model": None}
    if method == "random":
        rng = random.Random(seed)
        for i, row in enumerate(rows):
            candidates = [j for j, other in enumerate(rows) if j != i and other["question"] != row["question"] and other["gold_context"] != row["gold_context"]]
            if not candidates:
                raise ValueError(f"No valid random c- for row {i}")
            j = rng.choice(candidates)
            other = rows[j]
            row.update({"negative_example_id": other["example_id"], "negative_question": other["question"],
                        "negative_context": other["gold_context"], "negative_context_source": "random_pool"})
        return {"embedding_model": None}
    if method != "most_distant":
        raise ValueError(method)
    if not embedding_model:
        raise ValueError("Most Distant requires --embedding-model")
    import torch
    from transformers import AutoModel, AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(embedding_model)
    model = AutoModel.from_pretrained(embedding_model).to("cuda" if torch.cuda.is_available() else "cpu").eval()
    device = next(model.parameters()).device

    def encode(texts):
        vectors = []
        with torch.inference_mode():
            for start in range(0, len(texts), batch_size):
                batch = tokenizer(texts[start:start + batch_size], padding=True, truncation=True, max_length=512, return_tensors="pt").to(device)
                hidden = model(**batch).last_hidden_state
                mask = batch["attention_mask"].unsqueeze(-1).to(hidden.dtype)
                pooled = (hidden * mask).sum(1) / mask.sum(1).clamp_min(1)
                vectors.append(torch.nn.functional.normalize(pooled, p=2, dim=1).cpu())
        return torch.cat(vectors)

    embeddings = encode([row["gold_context"] for row in rows])
    similarity = embeddings @ embeddings.T
    for i, row in enumerate(rows):
        scores = similarity[i].clone()
        for j, other in enumerate(rows):
            if j == i or other["question"] == row["question"] or other["gold_context"] == row["gold_context"]:
                scores[j] = 1.0
        j = int(torch.argmin(scores).item())
        if j == i or rows[j]["gold_context"] == row["gold_context"]:
            raise ValueError(f"Could not find valid most-distant c- for row {i}")
        other = rows[j]
        row.update({"negative_example_id": other["example_id"], "negative_question": other["question"],
                    "negative_context": other["gold_context"], "negative_context_source": "contriever_msmarco_cosine_distance",
                    "negative_cosine_similarity": float(similarity[i, j]), "negative_context_index": j})
    del model
    return {"embedding_model": embedding_model, "embedding_pool_size": len(rows), "embedding_max_length": 512}


def write_topk_csv(path, records):
    with path.open("w", newline="", encoding="utf-8") as f:
        fields = ["index", "example_id", "method", "step", "distribution", "rank", "token_id", "token", "probability", "score"]
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for record in records:
            for method_name, trace in record["methods"].items():
                for dist, steps in trace["topk"].items():
                    for step, item in enumerate(steps):
                        for rank, (token_id, token, prob) in enumerate(zip(item["token_ids"], item["tokens"], item["probabilities"]), 1):
                            writer.writerow({"index": record["index"], "example_id": record["example_id"], "method": method_name,
                                             "step": step, "distribution": dist, "rank": rank, "token_id": token_id, "token": token,
                                             "probability": prob, "score": "unavailable"})
                for dist, steps in trace["contrastive_topk"].items():
                    for step, item in enumerate(steps):
                        for rank, (token_id, token, score, prob) in enumerate(zip(item["token_ids"], item["tokens"], item["scores"], item["probabilities"]), 1):
                            writer.writerow({"index": record["index"], "example_id": record["example_id"], "method": method_name,
                                             "step": step, "distribution": dist, "rank": rank, "token_id": token_id, "token": token,
                                             "probability": prob, "score": score})


def main(args):
    if not args.manifest_only and args.c_minus_method is None:
        raise ValueError("--c-minus-method is required for model execution")
    if args.alpha != 1.0:
        raise ValueError("Stage 2 is fixed to alpha=1.0")
    if args.manifest_only and args.sample_manifest:
        raise ValueError("--manifest-only cannot be combined with --sample-manifest")
    if not args.manifest_only and not args.sample_manifest and (not args.smoke_only and args.sample_size != 100):
        raise ValueError("Stage 2 without a manifest is fixed to sample_size=100")
    if args.model_name != ExperimentConfig.model_name:
        raise ValueError("Stage 2 is fixed to the configured Qwen3-8B model")
    if args.device.startswith("cuda"):
        import torch
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA is unavailable")
    rows = load_rows(args.input_file)
    for i, row in enumerate(rows):
        row["source_example_index"] = i
    if args.manifest_only:
        existing_results = args.existing_source_results or args.source_results
        manifest = build_new_sample_manifest(rows, existing_results, args.new_sample_size, args.seed)
        manifest_path = Path(args.output_dir) / "new400_sample_manifest.json"
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"manifest": str(manifest_path), "new_example_count": manifest["new_example_count"],
                          "overlap_with_existing": sorted(set(manifest["existing_source_example_indices"]) &
                                                            set(manifest["new_source_example_indices"]))}, indent=2))
        return
    if args.sample_manifest:
        manifest, selected_indices = load_sample_manifest(args.sample_manifest, rows)
        if args.smoke_only:
            selected_indices = selected_indices[:2]
        if args.sample_size != len(selected_indices):
            raise ValueError("--sample-size must equal the number of samples in --sample-manifest")
    else:
        source_indices = load_source_indices(args.source_results, 100)
        selected_indices = source_indices[:5] if args.smoke_only else source_indices
    selected = [rows[i] for i in selected_indices]
    embedding_meta = attach_contexts(rows, args.c_minus_method, args.seed, args.embedding_model, args.embedding_batch_size)
    selected = [rows[i] for i in selected_indices]
    for row in selected:
        if row["negative_context"] == row["gold_context"]:
            raise ValueError(f"c- equals c+ for example {row['example_id']}")
        row["negative_question_id"] = row.get("negative_example_id")
    print(json.dumps({"method": args.c_minus_method, "sample_size": len(selected), "seed": args.seed,
                      "examples": [{"example_id": r["example_id"], "negative_example_id": r["negative_example_id"], "c_minus": r["negative_context"]} for r in selected[:5]]}, ensure_ascii=False, indent=2))
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(args.model_name)
    tokenizer.truncation_side = "left"
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(args.model_name, torch_dtype=_dtype(torch, args.dtype)).to(args.device).eval()
    output_dir = Path(args.output_dir); trace_dir = output_dir / "traces"; trace_dir.mkdir(parents=True, exist_ok=True)
    records=[]; correct=0
    for index, row in enumerate(selected):
        streams = {"base": prompt(tokenizer, row["question"]), "relevant": prompt(tokenizer, row["question"], row["gold_context"]), "irrelevant": prompt(tokenizer, row["question"], row["negative_context"])}
        cfg = ExperimentConfig(model_name=args.model_name, dataset="NQ", alpha=args.alpha, sample_size=100, seed=args.seed, top_k=args.top_k, max_new_tokens=args.max_new_tokens, device=args.device, dtype=args.dtype, max_input_tokens=args.max_input_tokens, save_full_logits="all")
        trace = generate_trace(model, tokenizer, streams, row["answers_list"], METHOD, cfg, torch)
        arrays = trace.pop("full_logits")
        trace_path = trace_dir / f"{index:06d}-micd.npz"; np.savez_compressed(trace_path, **arrays)
        answer = answer_from_ids(tokenizer, trace["generated_ids"]); is_correct = contains_answer(answer, row["answers_list"]); correct += int(is_correct)
        trace.update({"answer": answer, "contains_answer": is_correct, "exact_match": any(a.lower() == answer.lower() for a in row["answers_list"]), "trace_file": str(trace_path)})
        records.append({"index": index, "source_example_index": row["source_example_index"], "example_id": row["example_id"], "question": row["question"], "gold_answers": row["answers_list"], "gold_ctx": row["gold_context"], "c_plus": row["gold_context"], "c_minus": row["negative_context"], "negative_context": row["negative_context"], "negative_example_id": row["negative_example_id"], "negative_question": row["negative_question"], "negative_context_source": row["negative_context_source"], "negative_cosine_similarity": row.get("negative_cosine_similarity"), "c_minus_method": args.c_minus_method, "seed": args.seed, "alpha": args.alpha, "model": args.model_name, "methods": {METHOD: trace}})
    with (output_dir / "results.jsonl").open("w", encoding="utf-8") as f:
        for record in records: f.write(json.dumps(record, ensure_ascii=False) + "\n")
    write_topk_csv(output_dir / "topk_analysis.csv", records)
    metrics = {"dataset":"NQ", "model":args.model_name, "sample_size":len(records), "alpha":args.alpha, "seed":args.seed, "c_minus_method":args.c_minus_method, "correct":correct, "accuracy":correct/len(records), "contains_answer":correct, "unique_negative_example_ids":len({r["negative_example_id"] for r in records}), "negative_same_as_current":sum(r["negative_example_id"] == r["example_id"] for r in records), "negative_context_same_as_c_plus":sum(r["negative_context"] == r["gold_ctx"] for r in records)}
    (output_dir / "metrics_summary.json").write_text(json.dumps(metrics, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    metadata = {"dataset":"NQ", "model":args.model_name, "sample_size":len(records), "alpha":args.alpha, "seed":args.seed, "top_k":args.top_k, "max_new_tokens":args.max_new_tokens, "max_input_tokens":args.max_input_tokens, "dtype":args.dtype, "enable_thinking":False, "do_sample":False, "save_full_logits":"all", "c_plus":"gold_ctx", "c_minus_method":args.c_minus_method, "fixed_context_source":"ContextualUnderstanding-ContrastiveDecoding/src/contrastive_decoding/run_qa_prompt.py" if args.c_minus_method.startswith("fixed") else None, **embedding_meta}
    (output_dir / "metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    (output_dir / "summary.md").write_text(f"# Stage 2: {args.c_minus_method}\n\nModel: {args.model_name}\nDataset: NQ\nSamples: {len(records)}\nAlpha: {args.alpha}\nSeed: {args.seed}\n\nCorrect: {correct}/{len(records)}\nAccuracy: {correct/len(records):.4f}\n", encoding="utf-8")
    print(json.dumps({"output_dir":str(output_dir), "samples":len(records), "correct":correct, "accuracy":correct/len(records)}, ensure_ascii=False))


if __name__ == "__main__":
    main(parse_args())
