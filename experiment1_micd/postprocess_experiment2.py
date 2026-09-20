#!/usr/bin/env python3
"""Rebuild Experiment 2 analysis files from an already completed results.jsonl."""

import argparse
import csv
import json
import re
import unicodedata
from pathlib import Path

from config import METHODS


def normalize(text):
    text = re.sub(r"\s+", " ", str(text).lower().strip())
    text = "".join(ch for ch in text if not unicodedata.category(ch).startswith("P"))
    return re.sub(r"\s+", " ", text).strip()


def exact_match(answer, aliases):
    return any(normalize(answer) == normalize(alias) for alias in aliases)


def load_results(path):
    with path.open(encoding="utf-8") as f:
        rows = [json.loads(line) for line in f]
    if len(rows) != 100:
        raise ValueError(f"Expected 100 result records, found {len(rows)}")
    required_methods = set(METHODS)
    for row_no, row in enumerate(rows, 1):
        if set(row.get("methods", {})) != required_methods:
            raise ValueError(f"Row {row_no} does not contain all four methods")
        for method in METHODS:
            data = row["methods"][method]
            generated = data.get("generated_ids", [])
            for key in ("selected_tokens", "topk", "contrastive_topk"):
                if key not in data:
                    raise ValueError(f"Row {row_no} method {method} missing {key}")
            lengths = [len(data["topk"].get(name, [])) for name in ("z0", "zp", "zm", "zp_minus_z0", "zp_minus_zm", "cad", "micd")]
            lengths += [len(data["contrastive_topk"].get(name, [])) for name in ("cad", "micd")]
            if any(length != len(generated) for length in lengths):
                raise ValueError(f"Row {row_no} method {method} has inconsistent trajectory/top-k lengths: {lengths}")
    return rows


def write_topk(path, rows):
    fields = ["index", "example_id", "method", "step", "distribution", "rank", "token_id", "decoded_token", "score", "probability"]
    distributions = ("z0", "zp", "zm", "zp_minus_z0", "zp_minus_zm", "cad", "micd")
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            for method in METHODS:
                topk = row["methods"][method]["topk"]
                for step in range(len(row["methods"][method]["generated_ids"])):
                    for distribution in distributions:
                        item = topk[distribution][step]
                        scores = item.get("scores", [None] * len(item["token_ids"]))
                        for rank, (token_id, token, score, probability) in enumerate(zip(item["token_ids"], item["tokens"], scores, item["probabilities"]), 1):
                            writer.writerow({"index": row["index"], "example_id": row["example_id"], "method": method,
                                             "step": step, "distribution": distribution, "rank": rank,
                                             "token_id": token_id, "decoded_token": token, "score": score,
                                             "probability": probability})


def selected_value(data, step):
    return data["selected_tokens"][step] if step < len(data["selected_tokens"]) else None


def contrastive_selected(data, name, step):
    generated = data["generated_ids"]
    if step >= len(generated):
        return None
    item = data["contrastive_topk"][name][step]
    token_id = generated[step]
    try:
        position = item["token_ids"].index(token_id)
    except ValueError:
        return {"token_id": token_id, "token": None, "score": None, "probability": None}
    return {"token_id": token_id, "token": item["tokens"][position], "score": item["scores"][position], "probability": item["probabilities"][position]}


def write_tokens(path, rows):
    fields = ["index", "example_id", "method", "step", "generated_token_id", "generated_token",
              "closed_token", "open_token", "cad_token", "micd_token", "gold_answer_token",
              "cad_score", "cad_probability", "micd_score", "micd_probability"]
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            aliases = row["gold_answers"]
            # The existing result trace records per-alias tokenization; canonical alias is used for this column.
            gold_ids = row["methods"]["micd"]["gold_aliases"][0].get("token_ids", [])
            max_steps = max(len(row["methods"][method]["generated_ids"]) for method in METHODS)
            for step in range(max_steps):
                tokens = {method: selected_value(row["methods"][method], step) for method in METHODS}
                gold = gold_ids[step] if step < len(gold_ids) else None
                for method in METHODS:
                    data = row["methods"][method]
                    if step >= len(data["generated_ids"]):
                        continue
                    cad = contrastive_selected(data, "cad", step)
                    micd = contrastive_selected(data, "micd", step)
                    writer.writerow({"index": row["index"], "example_id": row["example_id"], "method": method,
                                     "step": step, "generated_token_id": data["generated_ids"][step],
                                     "generated_token": tokens[method]["token"],
                                     "closed_token": json.dumps(tokens["closed_book"], ensure_ascii=False),
                                     "open_token": json.dumps(tokens["open_book"], ensure_ascii=False),
                                     "cad_token": json.dumps(tokens["cad"], ensure_ascii=False),
                                     "micd_token": json.dumps(tokens["micd"], ensure_ascii=False),
                                     "gold_answer_token": gold,
                                     "cad_score": cad["score"], "cad_probability": cad["probability"],
                                     "micd_score": micd["score"], "micd_probability": micd["probability"]})


def write_metadata(path, rows):
    first = rows[0]
    metadata = {"dataset": "NQ", "model": "/mnt/data/xiaowenxi/models/Qwen3-8B", "sample_size": len(rows),
                "alpha": first["alpha"], "seed": first["seed"], "selection_seed": 2023,
                "c_plus": "gold_ctx", "c_minus": "random another valid NQ example gold_context",
                "top_k": 10, "max_new_tokens": 15, "max_input_tokens": 2048,
                "dtype": "bfloat16", "enable_thinking": False, "do_sample": False, "temperature": 0,
                "save_full_logits": "none", "raw_full_logits_saved": False,
                "note": "Postprocessed from completed results.jsonl; no model inference was run."}
    path.write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_summary(metrics_path, summary_path, rows):
    summary = {method: {"samples": len(rows), "exact_match": sum(exact_match(r["methods"][method]["answer"], r["gold_answers"]) for r in rows)} for method in METHODS}
    for method in METHODS:
        summary[method]["accuracy"] = summary[method]["exact_match"] / len(rows)
    def pair(method):
        return {"method_correct_open_wrong": sum(exact_match(r["methods"][method]["answer"], r["gold_answers"]) and not exact_match(r["methods"]["open_book"]["answer"], r["gold_answers"]) for r in rows),
                "method_wrong_open_correct": sum(not exact_match(r["methods"][method]["answer"], r["gold_answers"]) and exact_match(r["methods"]["open_book"]["answer"], r["gold_answers"]) for r in rows),
                "both_correct": sum(exact_match(r["methods"][method]["answer"], r["gold_answers"]) and exact_match(r["methods"]["open_book"]["answer"], r["gold_answers"]) for r in rows),
                "both_wrong": sum(not exact_match(r["methods"][method]["answer"], r["gold_answers"]) and not exact_match(r["methods"]["open_book"]["answer"], r["gold_answers"]) for r in rows)}
    metrics = {"dataset": "NQ", "sample_size": len(rows), "alpha": rows[0]["alpha"], "seed": rows[0]["seed"], "methods": summary,
               "micd_vs_open_book": pair("micd"), "cad_vs_open_book": pair("cad"),
               "unique_negative_example_ids": len({r["negative_example_id"] for r in rows}),
               "negative_same_as_current": sum(r["negative_example_id"] == r["example_id"] for r in rows),
               "negative_context_same_as_c_plus": sum(r["negative_context"] == r["c_plus"] for r in rows)}
    metrics_path.write_text(json.dumps(metrics, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    lines = ["# Experiment 2: Random c-", "", "Model: Qwen3-8B", "Dataset: NQ", f"Sample size: {len(rows)}", f"Alpha: {rows[0]['alpha']}", f"Seed: {rows[0]['seed']}", "", "c+: gold context", "c-: random unrelated passage", "", "## Overall results", "", "| Method | Exact Match | Accuracy |", "|---|---:|---:|"]
    for method in METHODS:
        lines.append(f"| {method} | {summary[method]['exact_match']}/{len(rows)} | {summary[method]['accuracy']:.2%} |")
    lines += ["", "## c- checks", f"Unique negative_example_id: {metrics['unique_negative_example_ids']}", f"negative_example_id == example_id: {metrics['negative_same_as_current']}", f"c- == c+: {metrics['negative_context_same_as_c_plus']}", "", "## MICD vs Open-book", str(metrics["micd_vs_open_book"]), "", "## CAD vs Open-book", str(metrics["cad_vs_open_book"]), "", "## Full-logit note", "No full-vocabulary logits were saved in Experiment 2. Therefore z0/z+/z- top-k raw score fields that were absent from results.jsonl remain blank in topk_analysis.csv; probabilities are preserved from the completed run. Difference and CAD/MICD score fields present in results.jsonl are exported."]
    summary_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return metrics


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", default="outputs/experiment2_random_cminus_20260916")
    args = parser.parse_args()
    out = Path(args.output_dir)
    rows = load_results(out / "results.jsonl")
    write_topk(out / "topk_analysis.csv", rows)
    write_tokens(out / "token_analysis.csv", rows)
    metrics = write_summary(out / "metrics_summary.json", out / "summary.md", rows)
    write_metadata(out / "metadata.json", rows)
    print(json.dumps({"records": len(rows), "metrics": metrics, "output_dir": str(out)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
