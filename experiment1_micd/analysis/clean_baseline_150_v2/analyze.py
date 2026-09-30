#!/usr/bin/env python3
"""Analyze the shared-prompt 150-example run under EM and Qwen judge labels."""

import csv
import json
import re
from pathlib import Path

import numpy as np
from transformers import AutoTokenizer


ROOT = Path(__file__).resolve().parents[2]
RUN_DIR = ROOT / "outputs/clean_baseline_150_v2_20260927"
OUT_DIR = ROOT / "analysis/clean_baseline_150_v2"
MODEL_DIR = Path("/mnt/data/xiaowenxi/models/Qwen3-8B")
METHODS = ("closed_book", "open_book", "cad", "micd")


def load_records():
    with (RUN_DIR / "results.jsonl").open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle]


def load_arrays(record, method):
    trace_file = Path(record["methods"][method]["trace_file"])
    path = trace_file if trace_file.is_absolute() else ROOT / trace_file
    with np.load(path, allow_pickle=False) as data:
        return {key: data[key] for key in data.files}


def first_divergence(open_ids, micd_ids):
    for step, (open_id, micd_id) in enumerate(zip(open_ids, micd_ids)):
        if open_id != micd_id:
            return step, "token"
    if len(open_ids) != len(micd_ids):
        return min(len(open_ids), len(micd_ids)), "length"
    return None, "none"


def token_text(tokenizer, token_id):
    token = tokenizer.convert_ids_to_tokens(int(token_id))
    return str(token).replace("\n", "\\n")


def softmax(values):
    values = values.astype(np.float64)
    shifted = values - np.max(values)
    probabilities = np.exp(shifted)
    return probabilities / probabilities.sum()


def rank(values, token_id):
    return int(1 + np.sum(values > values[int(token_id)]))


def divergence_margins(record, tokenizer, step):
    arrays = load_arrays(record, "micd")
    z0 = arrays["z0"][step].astype(np.float64)
    zp = arrays["zp"][step].astype(np.float64)
    zm = arrays["zm"][step].astype(np.float64)
    micd = z0 + zp - zm
    open_id = int(record["methods"]["open_book"]["generated_ids"][step])
    micd_id = int(record["methods"]["micd"]["generated_ids"][step])
    values = {
        "z0": z0,
        "zp": zp,
        "zm": zm,
        "micd": micd,
    }
    margins = {
        "z0_m_minus_o": float(z0[micd_id] - z0[open_id]),
        "zp_m_minus_o": float(zp[micd_id] - zp[open_id]),
        "zm_m_minus_o": float(zm[micd_id] - zm[open_id]),
        "micd_m_minus_o": float(micd[micd_id] - micd[open_id]),
    }
    probabilities = {name: softmax(value) for name, value in values.items()}
    return {
        **margins,
        "open_token_id": open_id,
        "open_token": token_text(tokenizer, open_id),
        "micd_token_id": micd_id,
        "micd_token": token_text(tokenizer, micd_id),
        "open_z0": float(z0[open_id]),
        "micd_z0": float(z0[micd_id]),
        "open_zp": float(zp[open_id]),
        "micd_zp": float(zp[micd_id]),
        "open_zm": float(zm[open_id]),
        "micd_zm": float(zm[micd_id]),
        "open_micd_score": float(micd[open_id]),
        "micd_micd_score": float(micd[micd_id]),
        "open_zp_probability": float(probabilities["zp"][open_id]),
        "micd_zp_probability": float(probabilities["zp"][micd_id]),
        "open_zm_probability": float(probabilities["zm"][open_id]),
        "micd_zm_probability": float(probabilities["zm"][micd_id]),
        "open_micd_probability": float(probabilities["micd"][open_id]),
        "micd_micd_probability": float(probabilities["micd"][micd_id]),
        "open_zp_rank": rank(zp, open_id),
        "micd_zp_rank": rank(zp, micd_id),
        "open_zm_rank": rank(zm, open_id),
        "micd_zm_rank": rank(zm, micd_id),
        "open_micd_rank": rank(micd, open_id),
        "micd_micd_rank": rank(micd, micd_id),
        "interpretation": (
            "positive micd_m_minus_o means the MICD-selected token wins the final MICD score"
        ),
    }


def verdict(record, metric, method):
    if metric == "em":
        return record["methods"][method]["exact_match"] is True
    if metric == "judge":
        return record["methods"][method].get("judge", {}).get("correct") is True
    raise ValueError(metric)


def classify(records, metric):
    groups = {"A_open_correct_micd_correct": [], "B_open_correct_micd_wrong": [],
              "C_open_wrong_micd_correct": [], "D_open_wrong_micd_wrong": []}
    for record in records:
        open_correct = verdict(record, metric, "open_book")
        micd_correct = verdict(record, metric, "micd")
        if open_correct and micd_correct:
            key = "A_open_correct_micd_correct"
        elif open_correct and not micd_correct:
            key = "B_open_correct_micd_wrong"
        elif not open_correct and micd_correct:
            key = "C_open_wrong_micd_correct"
        else:
            key = "D_open_wrong_micd_wrong"
        groups[key].append(record)
    return groups


def paired_counts(records, metric):
    groups = classify(records, metric)
    return {key: len(value) for key, value in groups.items()}


def case_row(record, metric, category, tokenizer):
    open_trace = record["methods"]["open_book"]
    micd_trace = record["methods"]["micd"]
    step, kind = first_divergence(open_trace["generated_ids"], micd_trace["generated_ids"])
    row = {
        "metric": metric,
        "category": category,
        "index": record["index"],
        "source_example_index": record["source_example_index"],
        "example_id": record["example_id"],
        "question": record["question"],
        "gold_answers": json.dumps(record["gold_answers"], ensure_ascii=False),
        "open_answer": open_trace["answer"],
        "micd_answer": micd_trace["answer"],
        "cad_answer": record["methods"]["cad"]["answer"],
        "closed_answer": record["methods"]["closed_book"]["answer"],
        "negative_example_id": record.get("negative_example_id"),
        "negative_question": record.get("c_minus_question"),
        "first_divergence_step": step,
        "first_divergence_kind": kind,
        "open_length": len(open_trace["generated_ids"]),
        "micd_length": len(micd_trace["generated_ids"]),
        "open_termination": open_trace.get("termination_reason"),
        "micd_termination": micd_trace.get("termination_reason"),
        "open_correct": verdict(record, metric, "open_book"),
        "micd_correct": verdict(record, metric, "micd"),
        "judge_open_raw": open_trace.get("judge", {}).get("raw"),
        "judge_micd_raw": micd_trace.get("judge", {}).get("raw"),
    }
    if step is not None and kind == "token":
        row.update(divergence_margins(record, tokenizer, step))
    return row


def write_csv(path, rows):
    if not rows:
        path.write_text("\n", encoding="utf-8")
        return
    fields = []
    for row in rows:
        for key in row:
            if key not in fields:
                fields.append(key)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def compact(value, limit=500):
    text = re.sub(r"\s+", " ", str(value)).strip()
    return text if len(text) <= limit else text[: limit - 3] + "..."


def write_case_markdown(path, title, rows):
    lines = [f"# {title}", "", f"Cases: **{len(rows)}**", ""]
    for number, row in enumerate(rows, 1):
        lines.extend([
            f"## {number}. `{row['example_id']}`",
            "",
            f"- Question: {row['question']}",
            f"- Gold aliases: `{row['gold_answers']}`",
            f"- Open-book: `{row['open_answer']}`",
            f"- MICD: `{row['micd_answer']}`",
            f"- CAD: `{row['cad_answer']}`",
            f"- First divergence: step `{row.get('first_divergence_step')}` ({row.get('first_divergence_kind')})",
            f"- Negative example: `{row['negative_example_id']}`; {compact(row.get('negative_question'))}",
        ])
        if row.get("first_divergence_kind") == "token":
            lines.extend([
                "",
                f"- Open token: `{row['open_token']}` (id `{row['open_token_id']}`)",
                f"- MICD token: `{row['micd_token']}` (id `{row['micd_token_id']}`)",
                "",
                "| Margin at first divergence | Value |",
                "|---|---:|",
                f"| z0(MICD)-z0(Open) | {row['z0_m_minus_o']:.6f} |",
                f"| z+(MICD)-z+(Open) | {row['zp_m_minus_o']:.6f} |",
                f"| z-(MICD)-z-(Open) | {row['zm_m_minus_o']:.6f} |",
                f"| MICD(MICD)-MICD(Open) | {row['micd_m_minus_o']:.6f} |",
                "",
                "Positive final MICD margin means the MICD-selected token has the larger combined score.",
            ])
        lines.extend(["", "---", ""])
    path.write_text("\n".join(lines), encoding="utf-8")


def margin_summary(rows):
    fields = ("z0_m_minus_o", "zp_m_minus_o", "zm_m_minus_o", "micd_m_minus_o")
    output = []
    for metric in ("em", "judge"):
        for category in ("B_open_correct_micd_wrong", "C_open_wrong_micd_correct"):
            selected = [
                row for row in rows
                if row["metric"] == metric and row["category"] == category
                and row.get("first_divergence_kind") == "token"
            ]
            for field in fields:
                values = np.asarray([float(row[field]) for row in selected], dtype=np.float64)
                output.append({
                    "metric": metric,
                    "category": category.split("_", 1)[0],
                    "category_label": category,
                    "margin": field,
                    "n": int(values.size),
                    "mean": float(np.mean(values)) if values.size else None,
                    "median": float(np.median(values)) if values.size else None,
                    "std": float(np.std(values)) if values.size else None,
                    "positive_count": int(np.sum(values > 0)) if values.size else 0,
                    "positive_fraction": float(np.mean(values > 0)) if values.size else None,
                })
    return output


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    records = load_records()
    if len(records) != 150:
        raise ValueError(f"Expected 150 records, found {len(records)}")
    for record in records:
        if set(record.get("methods", {})) != set(METHODS):
            raise ValueError(f"Missing method in record {record.get('index')}")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR, local_files_only=True)
    all_case_rows = []
    summaries = {}
    for metric in ("em", "judge"):
        groups = classify(records, metric)
        summaries[metric] = paired_counts(records, metric)
        for category, category_records in groups.items():
            rows = [case_row(record, metric, category, tokenizer) for record in category_records]
            all_case_rows.extend(rows)
            short = category.split("_", 1)[0].lower()
            if short in ("b", "c"):
                write_case_markdown(OUT_DIR / f"{metric}_{short}_cases.md", f"{metric.upper()} {category}", rows)
                write_csv(OUT_DIR / f"{metric}_{short}_cases.csv", rows)

    write_csv(OUT_DIR / "margin_cases.csv", all_case_rows)
    margin_rows = margin_summary(all_case_rows)
    write_csv(OUT_DIR / "margin_summary.csv", margin_rows)
    summary = {
        "run_dir": str(RUN_DIR),
        "sample_count": len(records),
        "methods": list(METHODS),
        "primary_prompt": (
            "Answer the question using the provided context when available. Output only the final answer. "
            "Do not provide reasoning or explanation. Be concise, but include all necessary information. "
            "For list questions, include all requested items. Do not begin with 'The answer is'."
        ),
        "evaluation": {
            "em": "recorded normalized exact_match against any NQ alias",
            "judge": "same local Qwen3-8B judge; parsed YES is correct, otherwise wrong/unparsed",
            "judge_independent": False,
        },
        "paired_open_micd": summaries,
        "method_totals": {},
        "margin_summary_file": "margin_summary.csv",
    }
    for method in METHODS:
        values = [record["methods"][method] for record in records]
        summary["method_totals"][method] = {
            "n": len(values),
            "em_correct": sum(value["exact_match"] is True for value in values),
            "judge_correct": sum(value.get("judge", {}).get("correct") is True for value in values),
            "judge_parsed": sum(value.get("judge", {}).get("correct") is not None for value in values),
            "mean_f1": float(np.mean([value.get("f1", 0.0) for value in values])),
            "length_truncated": sum(value.get("length_truncated") is True for value in values),
        }
    (OUT_DIR / "summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    report_lines = [
        "# Clean 150 v2: unified short-answer prompt",
        "",
        "This is an offline analysis of the new run using the exact shared prompt requested for all four methods.",
        "The sample manifest is reused from the previous 150-example run; no previous output is overwritten.",
        "",
        "## Paired Open-book -> MICD outcomes",
        "",
        "| Evaluation | A: both correct | B: Open correct / MICD wrong | C: Open wrong / MICD correct | D: both wrong |",
        "|---|---:|---:|---:|---:|",
    ]
    for metric, label in (("em", "EM"), ("judge", "LLM judge")):
        counts = summaries[metric]
        report_lines.append(
            f"| {label} | {counts['A_open_correct_micd_correct']} | {counts['B_open_correct_micd_wrong']} | "
            f"{counts['C_open_wrong_micd_correct']} | {counts['D_open_wrong_micd_wrong']} |"
        )
    report_lines += [
        "",
        "## Method totals",
        "",
        "| Method | N | EM correct | LLM judge correct | Judge parsed | Mean F1 | Truncated |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for method in METHODS:
        value = summary["method_totals"][method]
        report_lines.append(
            f"| {method} | {value['n']} | {value['em_correct']} | {value['judge_correct']} | "
            f"{value['judge_parsed']} | {value['mean_f1']:.4f} | {value['length_truncated']} |"
        )
    report_lines += [
        "",
        "## First-divergence margin summaries",
        "",
        "The following margins are calculated only for B/C cases with a token-level first divergence. `m` is the MICD-selected token and `o` is the Open-book-selected token.",
        "",
        "| Evaluation | Group | Margin | N | Mean | Median | SD | Positive fraction |",
        "|---|---|---|---:|---:|---:|---:|---:|",
    ]
    for row in margin_rows:
        report_lines.append(
            f"| {row['metric']} | {row['category']} | {row['margin']} | {row['n']} | "
            f"{row['mean'] if row['mean'] is not None else 'NA'} | "
            f"{row['median'] if row['median'] is not None else 'NA'} | "
            f"{row['std'] if row['std'] is not None else 'NA'} | "
            f"{row['positive_fraction'] if row['positive_fraction'] is not None else 'NA'} |"
        )
    report_lines += [
        "",
        "## Margin definition",
        "",
        "For each B/C case, margins are measured at the first free-running token divergence, where both methods have the same prior generated prefix:",
        "",
        "- `z0(m)-z0(o)`: question-only raw-logit margin between the MICD token m and Open-book token o.",
        "- `z+(m)-z+(o)`: relevant-context raw-logit margin.",
        "- `z-(m)-z-(o)`: irrelevant-context raw-logit margin.",
        "- `MICD(m)-MICD(o)`: `(z0 + z+ - z-)(m) - (z0 + z+ - z-)(o)`; positive means MICD selects m over o.",
        "",
        "The LLM judge is the same Qwen3-8B checkpoint used for generation and is therefore not an independent evaluator. "
        "EM and judge classifications are reported separately; disagreements should be manually audited rather than treated as ground truth.",
        "",
        "The margin tables describe token-selection associations at the first divergence. They do not establish a causal mechanism.",
    ]
    (OUT_DIR / "analysis_report.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")

    print(json.dumps({"output_dir": str(OUT_DIR), "summary": summary}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
