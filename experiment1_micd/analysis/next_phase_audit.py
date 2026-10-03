#!/usr/bin/env python3
"""Freeze and audit the clean-150 baseline before control experiments.

Offline only: reads results.jsonl and saved NPZ traces, and writes new audit
artifacts. It never loads a model and never changes the source run.
"""

import csv
import json
import random
from collections import Counter
from pathlib import Path

import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RUN_DIR = PROJECT_ROOT / "outputs/clean_baseline_150_v2_20260927"
OUT_DIR = PROJECT_ROOT / "analysis/next_phase_audit"
MANUAL_REVIEW_SIZE = 50
MANUAL_REVIEW_SEED = 20261001


def load_records():
    with (RUN_DIR / "results.jsonl").open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle]


def first_divergence(open_ids, micd_ids):
    for step, (open_id, micd_id) in enumerate(zip(open_ids, micd_ids)):
        if open_id != micd_id:
            return step, "token"
    if len(open_ids) != len(micd_ids):
        return min(len(open_ids), len(micd_ids)), "length"
    return None, "none"


def judge_correct(record, method):
    return record["methods"][method].get("judge", {}).get("correct") is True


def group(record):
    open_correct = judge_correct(record, "open_book")
    micd_correct = judge_correct(record, "micd")
    if open_correct and micd_correct:
        return "A"
    if open_correct and not micd_correct:
        return "B"
    if not open_correct and micd_correct:
        return "C"
    return "D"


def trace_path(record):
    path = Path(record["methods"]["micd"]["trace_file"])
    return path if path.is_absolute() else PROJECT_ROOT / path


def contribution_row(record):
    open_method = record["methods"]["open_book"]
    micd_method = record["methods"]["micd"]
    step, kind = first_divergence(open_method["generated_ids"], micd_method["generated_ids"])
    row = {
        "index": record["index"],
        "source_example_index": record["source_example_index"],
        "example_id": record["example_id"],
        "question": record["question"],
        "judge_group": group(record),
        "open_judge_correct": judge_correct(record, "open_book"),
        "micd_judge_correct": judge_correct(record, "micd"),
        "first_divergence_step": step,
        "first_divergence_kind": kind,
        "open_length": len(open_method["generated_ids"]),
        "micd_length": len(micd_method["generated_ids"]),
        "open_termination": open_method.get("termination_reason"),
        "micd_termination": micd_method.get("termination_reason"),
        "open_answer": open_method["answer"],
        "micd_answer": micd_method["answer"],
    }
    if kind != "token":
        return row

    with np.load(trace_path(record), allow_pickle=False) as trace:
        z0 = trace["z0"][step].astype(np.float64)
        zp = trace["zp"][step].astype(np.float64)
        zm = trace["zm"][step].astype(np.float64)
    open_id = int(open_method["generated_ids"][step])
    micd_id = int(micd_method["generated_ids"][step])
    open_margin = float(zp[micd_id] - zp[open_id])
    z0_contribution = float(z0[micd_id] - z0[open_id])
    minus_zm_contribution = float(-(zm[micd_id] - zm[open_id]))
    final_margin = float(
        (z0[micd_id] + zp[micd_id] - zm[micd_id])
        - (z0[open_id] + zp[open_id] - zm[open_id])
    )
    if abs(z0_contribution) > abs(minus_zm_contribution):
        dominant = "z0"
    elif abs(minus_zm_contribution) > abs(z0_contribution):
        dominant = "-z-"
    else:
        dominant = "tie"
    row.update({
        "open_token_id": open_id,
        "micd_token_id": micd_id,
        "open_margin_zplus_micd_minus_open": open_margin,
        "z0_contribution_micd_minus_open": z0_contribution,
        "minus_zminus_contribution_micd_minus_open": minus_zm_contribution,
        "final_micd_margin_micd_minus_open": final_margin,
        "dominant_contribution": dominant,
    })
    return row


def write_csv(path, rows):
    if not rows:
        path.write_text("\n", encoding="utf-8")
        return
    fields = []
    for row in rows:
        for field in row:
            if field not in fields:
                fields.append(field)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def make_manual_review(records):
    rng = random.Random(MANUAL_REVIEW_SEED)
    selected = sorted(rng.sample(records, MANUAL_REVIEW_SIZE), key=lambda row: row["index"])
    rows = []
    for record in selected:
        methods = record["methods"]
        rows.append({
            "index": record["index"],
            "example_id": record["example_id"],
            "question": record["question"],
            "gold_answers": record["gold_answers"],
            "gold_context": record["gold_ctx"],
            "negative_example_id": record["negative_example_id"],
            "negative_question": record["c_minus_question"],
            "closed_answer": methods["closed_book"]["answer"],
            "open_answer": methods["open_book"]["answer"],
            "cad_answer": methods["cad"]["answer"],
            "micd_answer": methods["micd"]["answer"],
            "saved_open_judge": methods["open_book"].get("judge", {}).get("correct"),
            "saved_micd_judge": methods["micd"].get("judge", {}).get("correct"),
            "review_answered_open": None,
            "review_answer_correct_open": None,
            "review_context_supported_open": None,
            "review_answered_micd": None,
            "review_answer_correct_micd": None,
            "review_context_supported_micd": None,
            "review_notes": None,
        })
    return rows


def write_report(records, contribution_rows, manual_rows):
    negative_ids = Counter(str(record["negative_example_id"]) for record in records)
    negative_questions = Counter(record["c_minus_question"] for record in records)
    groups = Counter(row["judge_group"] for row in contribution_rows)
    token_rows = [row for row in contribution_rows if row["first_divergence_kind"] == "token"]
    bc_rows = [row for row in token_rows if row["judge_group"] in {"B", "C"}]
    dominant = Counter(row["dominant_contribution"] for row in bc_rows)
    lines = [
        "# Next-phase baseline audit",
        "",
        "This audit reads the existing clean-150 results and full logits only. It does not run Qwen3-8B and does not modify the source output.",
        "",
        "## Frozen baseline",
        "",
        f"- Run: `{RUN_DIR}`",
        f"- Records: `{len(records)}`; unique example IDs: `{len({record['example_id'] for record in records})}`",
        f"- Fixed negative example IDs: `{len(negative_ids)}`",
        f"- Fixed negative questions: `{len(negative_questions)}`",
        f"- Negative example: `{next(iter(negative_ids))}`; question: `{next(iter(negative_questions))}`",
        "- The 150 records therefore use the same negative context, inherited from `attach_counterfactual_contexts` selecting the first valid different row.",
        "",
        "## Saved judge paired outcomes",
        "",
        f"- A: `{groups['A']}`",
        f"- B: `{groups['B']}`",
        f"- C: `{groups['C']}`",
        f"- D: `{groups['D']}`",
        "",
        "The saved judge is the same Qwen3-8B checkpoint used for generation, so these are operational labels, not independent human labels.",
        "",
        "## First divergence",
        "",
        f"- All 150: step 0 = `{sum(row['first_divergence_step'] == 0 for row in contribution_rows)}`, later token step = `{sum(row['first_divergence_kind'] == 'token' and row['first_divergence_step'] > 0 for row in contribution_rows)}`, no token divergence/length-only = `{sum(row['first_divergence_kind'] != 'token' for row in contribution_rows)}`.",
        f"- B/C only: token-level rows = `{len(bc_rows)}`; step 0 = `{sum(row['first_divergence_step'] == 0 for row in bc_rows)}`; later = `{sum(row['first_divergence_step'] > 0 for row in bc_rows)}`.",
        "",
        "## Contribution decomposition",
        "",
        "At a token-level first divergence, Open-book and MICD have the same generated prefix. For Open token `o` and MICD token `m`:",
        "",
        "```text",
        "Open margin = z+(m) - z+(o)",
        "MICD margin = Open margin + [z0(m)-z0(o)] - [z-(m)-z-(o)]",
        "             = Open margin + z0 contribution + (-z-) contribution",
        "```",
        "",
        f"Among the `{len(bc_rows)}` B/C token-divergence cases, absolute contribution is dominated by `z0` in `{dominant['z0']}`, by `-z-` in `{dominant['-z-']}`, and tied in `{dominant['tie']}`.",
        "",
        "This decomposition identifies the score source associated with the first token change. It does not establish that the source caused the final semantic answer to be correct or incorrect.",
        "",
        "## Evaluation protocol to freeze before new runs",
        "",
        "Each manually reviewed method answer should receive three separate labels:",
        "",
        "1. `answered`: the output attempts an answer rather than only refusing or saying the context is insufficient.",
        "2. `answer_correct`: the answer is correct under open-domain QA. It may use model knowledge when the context does not contain the answer.",
        "3. `context_supported`: the provided context explicitly supports the answer. This is descriptive and does not override open-domain correctness.",
        "",
        "For list questions, all requested items must be present unless the gold annotation itself represents alternatives. Multiple required list items must not be treated as interchangeable aliases.",
        "",
        f"A deterministic `{len(manual_rows)}`-item manual review panel was generated with seed `{MANUAL_REVIEW_SEED}`. It contains blank review columns and should be completed before treating judge labels as frozen ground truth.",
        "",
        "## Next execution gate",
        "",
        "Do not start the unified-prefix or evidence-insufficient controls until the manual panel has been reviewed or an independent judge model has been selected. The current machine has Qwen3-8B and Contriever-MS MARCO locally, but no separate judge checkpoint was found in the model directory.",
        "",
    ]
    return "\n".join(lines)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    records = load_records()
    if len(records) != 150:
        raise ValueError(f"Expected 150 clean baseline records, found {len(records)}")
    contribution_rows = [contribution_row(record) for record in records]
    manual_rows = make_manual_review(records)
    write_csv(OUT_DIR / "first_divergence_all.csv", contribution_rows)
    write_csv(OUT_DIR / "first_divergence_bc.csv", [row for row in contribution_rows if row["judge_group"] in {"B", "C"}])
    write_csv(OUT_DIR / "manual_review_50.csv", manual_rows)
    (OUT_DIR / "audit_report.md").write_text(write_report(records, contribution_rows, manual_rows), encoding="utf-8")
    (OUT_DIR / "evaluation_protocol.md").write_text(
        "# Frozen evaluation protocol\n\n"
        "The next controls must preserve three separate labels per method answer:\n\n"
        "- `answered`: did the model attempt an answer?\n"
        "- `answer_correct`: is the answer correct under open-domain QA, regardless of whether c+ contains the answer?\n"
        "- `context_supported`: does c+ explicitly support the answer?\n\n"
        "A refusal is not automatically wrong. A refusal is reasonable when the answer is not supported by the evidence and the model has no reliable answer. A list question must include all requested items; list items are not interchangeable aliases.\n\n"
        "The saved same-Qwen judge remains an auxiliary label until the 50-item manual review is completed or an independent judge is selected.\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "records": len(records),
        "bc_token_divergences": sum(row["judge_group"] in {"B", "C"} and row["first_divergence_kind"] == "token" for row in contribution_rows),
        "manual_review": len(manual_rows),
        "output": str(OUT_DIR),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
