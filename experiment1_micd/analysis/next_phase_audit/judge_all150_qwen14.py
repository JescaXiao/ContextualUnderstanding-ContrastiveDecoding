#!/usr/bin/env python3
"""Rejudge all clean-150 answers with the independent Qwen3-14B judge.

This is an offline evaluation pass over existing answers. It does not rerun
Qwen3-8B generation and never modifies the source results or NPZ traces.
"""

import argparse
import json
import sys
from pathlib import Path

from transformers import AutoTokenizer


SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1]
ANALYSIS_DIR = PROJECT_ROOT / "analysis" / "next_phase_audit"

sys.path.insert(0, str(SCRIPT_DIR))
sys.path.insert(0, str(PROJECT_ROOT / "analysis"))
import judge_bc_qwen14 as judge  # noqa: E402


def independent_group(judge_row):
    open_correct = judge_row["methods"]["open_book"]["label"] == "CORRECT"
    micd_correct = judge_row["methods"]["micd"]["label"] == "CORRECT"
    if open_correct and micd_correct:
        return "A"
    if open_correct and not micd_correct:
        return "B"
    if not open_correct and micd_correct:
        return "C"
    return "D"


def record_for_new_group(record, old_row, judge_row):
    row = dict(old_row)
    row["judge_group"] = independent_group(judge_row)
    row["qwen14_open_label"] = judge_row["methods"]["open_book"]["label"]
    row["qwen14_micd_label"] = judge_row["methods"]["micd"]["label"]
    row["qwen14_cad_label"] = judge_row["methods"]["cad"]["label"]
    row["qwen14_closed_label"] = judge_row["methods"]["closed_book"]["label"]
    return row


def write_record(path, rows, judge_rows, judge_model):
    bc_rows = [row for row in rows if row["judge_group"] in {"B", "C"}]
    counts = {
        "all_records": len(rows),
        "qwen14_groups": {group: sum(row["judge_group"] == group for row in rows) for group in ("A", "B", "C", "D")},
        "bc_cases": len(bc_rows),
        "bc_step0": sum(row["first_divergence_step"] == 0 for row in bc_rows),
        "bc_later_token": sum(row["first_divergence_kind"] == "token" and row["first_divergence_step"] > 0 for row in bc_rows),
        "bc_length_only_or_none": sum(row["first_divergence_kind"] != "token" for row in bc_rows),
        "all_step0": sum(row["first_divergence_step"] == 0 for row in rows),
        "all_later_token": sum(row["first_divergence_kind"] == "token" and row["first_divergence_step"] > 0 for row in rows),
        "all_length_only_or_none": sum(row["first_divergence_kind"] != "token" for row in rows),
        "dominant_z0_bc": sum(row.get("dominant_contribution") == "z0" for row in bc_rows),
        "dominant_minus_zminus_bc": sum(row.get("dominant_contribution") == "-z-" for row in bc_rows),
        "dominant_tie_bc": sum(row.get("dominant_contribution") == "tie" for row in bc_rows),
        "judge_labels": {
            method: {
                label: sum(item["methods"][method]["label"] == label for item in judge_rows)
                for label in ("CORRECT", "INCORRECT", "REFUSAL", None)
            }
            for method in judge.METHODS
        },
    }
    lines = [
        "# Clean-150 first-divergence record after independent rejudgment",
        "",
        "This record was generated from existing clean-150 answers and saved NPZ traces. It does not rerun Qwen3-8B generation and does not modify source results.",
        "",
        "## Evaluation basis",
        "",
        f"- Independent judge: `{judge_model}`",
        "- All 150 records were judged for Closed-book, Open-book, CAD, and MICD.",
        "- B/C are selected from the new Qwen3-14B labels: B = Open-book CORRECT and MICD not CORRECT; C = Open-book not CORRECT and MICD CORRECT.",
        "- REFUSAL is retained as a separate judge label and is not counted as correct for paired grouping.",
        "- Current clean-150 c- is fixed: NQ example `-5501481664893105662`, question `who proposed that electrons behave like waves and particles`.",
        "",
        "## New groups",
        "",
        f"- A = `{counts['qwen14_groups']['A']}`, B = `{counts['qwen14_groups']['B']}`, C = `{counts['qwen14_groups']['C']}`, D = `{counts['qwen14_groups']['D']}`.",
        f"- B/C total = `{counts['bc_cases']}`; B/C step 0 = `{counts['bc_step0']}` ({counts['bc_step0']/counts['bc_cases']:.1%} if nonzero); later token step = `{counts['bc_later_token']}`; length-only/no token divergence = `{counts['bc_length_only_or_none']}`.",
        "",
        "## First-divergence distribution",
        "",
        f"- All 150: step 0 = `{counts['all_step0']}` ({counts['all_step0']/len(rows):.1%}); later token divergence = `{counts['all_later_token']}`; length-only/no token divergence = `{counts['all_length_only_or_none']}`.",
        f"- In the new B/C subset, the larger absolute added term is z0 in `{counts['dominant_z0_bc']}`, -z- in `{counts['dominant_minus_zminus_bc']}`, and tied in `{counts['dominant_tie_bc']}`.",
        "",
        "At alpha=1, the first shared-prefix divergence decomposes as:",
        "",
        "```text",
        "MICD margin(m,o) = [z+(m)-z+(o)] + [z0(m)-z0(o)] + [-z-(m)+z-(o)]",
        "```",
        "",
        "The contribution counts are descriptive comparisons at the first divergence, not causal claims.",
        "",
        "## New B/C cases",
        "",
        "| Group | Example ID | Step | Dominant term | Question |",
        "|---|---|---:|---|---|",
    ]
    for row in bc_rows:
        lines.append(f"| {row['judge_group']} | `{row['example_id']}` | {row['first_divergence_step']} | {row.get('dominant_contribution', 'unavailable')} | {judge.md_cell(judge.short(row['question'], 180))} |")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return counts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--judge-model", required=True)
    parser.add_argument("--generation-tokenizer", required=True)
    parser.add_argument("--output-dir", default=str(ANALYSIS_DIR))
    args = parser.parse_args()

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    records = judge.load_records()
    if len(records) != 150:
        raise ValueError(f"Expected 150 records, found {len(records)}")
    old_rows = [judge.contribution_row(record) for record in records]

    print(f"Loading independent judge from {args.judge_model}", flush=True)
    tokenizer = judge.AutoTokenizer.from_pretrained(args.judge_model, local_files_only=True)
    model = judge.AutoModelForCausalLM.from_pretrained(
        args.judge_model,
        torch_dtype="auto",
        device_map="auto",
        local_files_only=True,
    )
    generation_tokenizer = AutoTokenizer.from_pretrained(args.generation_tokenizer, local_files_only=True)

    judge_rows = []
    for number, record in enumerate(records, start=1):
        print(f"Judging record {number}/{len(records)}: {record['example_id']}", flush=True)
        method_rows = {}
        for method in judge.METHODS:
            result = judge.judge_one(
                model,
                tokenizer,
                record["question"],
                record["gold_answers"],
                record["methods"][method]["answer"],
            )
            method_rows[method] = {**result, "candidate": record["methods"][method]["answer"]}
        judge_rows.append({
            "example_id": record["example_id"],
            "index": record["index"],
            "judge_model": args.judge_model,
            "methods": method_rows,
        })

    rows = [record_for_new_group(record, old_row, judge_row) for record, old_row, judge_row in zip(records, old_rows, judge_rows)]
    bc_records = [record for record, row in zip(records, rows) if row["judge_group"] in {"B", "C"}]
    bc_rows = [row for row in rows if row["judge_group"] in {"B", "C"}]

    (out_dir / "qwen14_judge_all150.jsonl").write_text(
        "\n".join(json.dumps(item, ensure_ascii=False) for item in judge_rows) + "\n",
        encoding="utf-8",
    )
    token_rows = []
    for record, row in zip(records, rows):
        if row["judge_group"] not in {"B", "C"}:
            continue
        token_rows.append({
            "example_id": row["example_id"],
            "index": row["index"],
            "judge_group": row["judge_group"],
            "qwen14_open_label": row["qwen14_open_label"],
            "qwen14_micd_label": row["qwen14_micd_label"],
            "question": row["question"],
            "first_divergence_step": row["first_divergence_step"],
            "first_divergence_kind": row["first_divergence_kind"],
            "open_length": row["open_length"],
            "micd_length": row["micd_length"],
            "open_token_id": row.get("open_token_id"),
            "micd_token_id": row.get("micd_token_id"),
            "open_margin_zplus": row.get("open_margin_zplus_micd_minus_open"),
            "z0_contribution": row.get("z0_contribution_micd_minus_open"),
            "minus_zminus_contribution": row.get("minus_zminus_contribution_micd_minus_open"),
            "final_micd_margin": row.get("final_micd_margin_micd_minus_open"),
            "dominant_contribution": row.get("dominant_contribution"),
            "negative_example_id": record["negative_example_id"],
        })
    judge.write_csv(out_dir / "first_divergence_contribution_qwen14_bc.csv", token_rows)
    counts = write_record(out_dir / "phase1_first_divergence_record_qwen14.md", rows, judge_rows, args.judge_model)
    judge.write_readable_report(
        out_dir / "b_c_readable_qwen14_all150.md",
        bc_records,
        rows,
        judge_rows,
        generation_tokenizer,
        args.generation_tokenizer,
        selection_description="the new all-150 independent Qwen3-14B judgment",
    )
    summary = {
        "judge_model": args.judge_model,
        "source_run": str(judge.RUN_DIR),
        "records_judged": len(judge_rows),
        "methods_per_record": len(judge.METHODS),
        "judge_calls": len(judge_rows) * len(judge.METHODS),
        "first_divergence": counts,
        "new_groups": counts["qwen14_groups"],
        "new_b_c_example_ids": [record["example_id"] for record in bc_records],
    }
    (out_dir / "qwen14_judge_all150_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"records_judged": len(judge_rows), "judge_calls": len(judge_rows) * len(judge.METHODS), "new_groups": counts["qwen14_groups"], "bc": len(bc_records), "output": str(out_dir)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
