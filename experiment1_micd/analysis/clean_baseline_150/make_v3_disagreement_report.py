#!/usr/bin/env python3
"""Render Open-book/MICD disagreement cases from the 137-example rerun."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
RESULTS = ROOT / "outputs/clean_baseline_150_v3_137_20261011/results.jsonl"
OUTPUT = ROOT / "outputs/clean_baseline_150_v3_137_20261011/method_disagreement_cases.md"
METHODS = ("closed_book", "open_book", "cad", "micd")


def block(value):
    text = str(value).strip() or "<empty>"
    return "\n".join("> " + line if line else ">" for line in text.splitlines())


def flag(value):
    return "Yes" if bool(value) else "No"


def main():
    rows = [json.loads(line) for line in RESULTS.read_text(encoding="utf-8").splitlines() if line.strip()]
    selected = []
    for row in rows:
        open_result = row["methods"]["open_book"]
        micd_result = row["methods"]["micd"]
        em_changed = bool(open_result["exact_match"]) != bool(micd_result["exact_match"])
        contains_changed = bool(open_result["contains_answer"]) != bool(micd_result["contains_answer"])
        if em_changed or contains_changed:
            selected.append((row, em_changed, contains_changed))

    lines = [
        "# Clean-150 v3: Open-book / MICD disagreement cases",
        "",
        "This report is generated only from the completed 137-example rerun. The 13 examples whose Open-book prompt exceeded 2048 input tokens were excluded before generation. No judge was run.",
        "",
        "## Selection",
        "",
        f"- Total rerun examples: **{len(rows)}**",
        f"- Open-book vs MICD EM disagreements: **{sum(item[1] for item in selected)}**",
        f"- Open-book vs MICD contains-answer disagreements: **{sum(item[2] for item in selected)}**",
        f"- Unique cases shown here: **{len(selected)}**",
        "",
        "EM is normalized exact match against any NQ gold alias. Contains-answer is the historical case-insensitive substring check against any alias. The full generated answer is shown; no first-line truncation is applied.",
        "",
        "## Cases",
        "",
    ]
    for number, (row, em_changed, contains_changed) in enumerate(selected, start=1):
        lines += [
            f"### {number}. `{row['example_id']}`",
            "",
            f"**Question:** {row['question']}",
            "",
            f"**Gold answers:** {json.dumps(row['gold_answers'], ensure_ascii=False)}",
            f"**Source example index:** `{row['source_example_index']}`",
            f"**Open-book vs MICD EM changed:** {flag(em_changed)}",
            f"**Open-book vs MICD contains-answer changed:** {flag(contains_changed)}",
            "",
            "| Method | EM | Contains answer | Generation length | Termination |",
            "|---|---:|---:|---:|---|",
        ]
        for method in METHODS:
            result = row["methods"][method]
            lines.append(
                f"| {method} | {flag(result['exact_match'])} | {flag(result['contains_answer'])} | {result['generation_length']} | {result['termination_reason']} |"
            )
        lines += ["", "**Closed-book:**", "", block(row["methods"]["closed_book"]["answer"]), ""]
        lines += ["**Open-book:**", "", block(row["methods"]["open_book"]["answer"]), ""]
        lines += ["**CAD:**", "", block(row["methods"]["cad"]["answer"]), ""]
        lines += ["**MICD:**", "", block(row["methods"]["micd"]["answer"]), "", "---", ""]

    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"total": len(rows), "disagreement_cases": len(selected), "output": str(OUTPUT)}))


if __name__ == "__main__":
    main()
