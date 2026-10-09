#!/usr/bin/env python3
"""Render the saved c- branch continuations as a readable report.

Formatting only: this script reads negative_branch_continuations.jsonl and
does not load a model or regenerate any text.
"""

import json
import csv
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
DATA = ROOT / "negative_dominant_continuations"
SOURCE = DATA / "negative_branch_continuations.jsonl"
PAIRED_SOURCE = DATA / "negative_dominant_continuations.jsonl"
PATTERNS = DATA / "negative_branch_patterns.csv"
OUTPUT = DATA / "readable_report.md"
COMPARISON_OUTPUT = DATA / "negative_vs_open_comparison.csv"

REFUSAL_RE = re.compile(
    r"\b(?:cannot|can't|can not|unable to|don't know|do not know|does not mention|"
    r"doesn't mention|does not contain|doesn't contain|not mentioned|not provided|information is unavailable|"
    r"no information|not enough information|cannot be determined|not specified|"
    r"not stated)\b",
    re.IGNORECASE,
)


def load_rows():
    return [json.loads(line) for line in SOURCE.read_text(encoding="utf-8").splitlines() if line.strip()]


def load_patterns():
    with PATTERNS.open(encoding="utf-8", newline="") as handle:
        return {row["example_id"]: row for row in csv.DictReader(handle)}


def load_paired_continuations():
    rows = [
        json.loads(line)
        for line in PAIRED_SOURCE.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    return {row["example_id"]: row for row in rows}


def normalize(text):
    return re.sub(r"\s+", " ", str(text).lower().strip())


def behavior(text):
    return "refusal_like" if REFUSAL_RE.search(str(text)) else "normal_answering"


def comparison(negative, micd):
    if normalize(negative) == normalize(micd):
        return "same_as_micd"
    if behavior(negative) != behavior(micd):
        return "behavior_difference"
    return "answer_content_difference"


def branch_comparison(open_answer, negative_answer):
    open_refusal = behavior(open_answer) == "refusal_like"
    negative_refusal = behavior(negative_answer) == "refusal_like"
    if normalize(open_answer) == normalize(negative_answer):
        return "same_continuation"
    if not open_refusal and negative_refusal:
        return "open_answer_negative_refusal"
    if open_refusal and not negative_refusal:
        return "open_refusal_negative_answer"
    if not open_refusal and not negative_refusal:
        return "both_answering_content_difference"
    return "both_refusal_content_difference"


def code(text):
    return f"`{str(text).replace('`', '\\`')}`"


def block(text):
    text = str(text).strip()
    return "\n".join("> " + line if line else ">" for line in text.splitlines())


def main():
    rows = load_rows()
    patterns = load_patterns()
    paired = load_paired_continuations()
    missing_paired = [row["example_id"] for row in rows if row["example_id"] not in paired]
    if missing_paired:
        raise RuntimeError(f"missing paired Open-book continuations: {missing_paired}")
    negative_behavior = Counter(behavior(row["negative_branch_answer"]) for row in rows)
    comparisons = Counter(comparison(row["negative_branch_answer"], row["micd_answer"]) for row in rows)
    pattern_counts = Counter(patterns[row["example_id"]]["pattern"] for row in rows)
    branch_comparisons = Counter(
        branch_comparison(paired[row["example_id"]]["open_answer"], row["negative_branch_answer"])
        for row in rows
    )
    open_behavior = Counter(behavior(paired[row["example_id"]]["open_answer"]) for row in rows)

    comparison_rows = []
    for row in rows:
        open_row = paired[row["example_id"]]
        comparison_rows.append({
            "example_id": row["example_id"],
            "question": row["question"],
            "gold_answers": row["gold_answers"],
            "open_first_token": row["open_first_token"],
            "negative_first_token": row["negative_first_token"],
            "open_continuation_answer": open_row["open_answer"],
            "negative_branch_answer": row["negative_branch_answer"],
            "open_behavior": behavior(open_row["open_answer"]),
            "negative_behavior": behavior(row["negative_branch_answer"]),
            "branch_comparison": branch_comparison(open_row["open_answer"], row["negative_branch_answer"]),
            "open_generation_length": open_row["open_generation_length"],
            "open_termination": open_row["open_termination"],
            "negative_generation_length": row["negative_generation_length"],
            "negative_termination": row["negative_termination"],
            "negative_pattern": patterns[row["example_id"]]["pattern"],
        })
    with COMPARISON_OUTPUT.open("w", encoding="utf-8", newline="") as handle:
        fields = list(comparison_rows[0])
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(comparison_rows)
    lines = [
        "# Negative-Branch Continuation Analysis",
        "",
        "This report uses the saved c- / z- branch continuations. It does not rerun the original clean-150 experiment and does not modify the original results or traces.",
        "",
        "## What was continued",
        "",
        "For each selected case, the report continues only the negative branch:",
        "",
        "1. Use the existing `question + c-` prompt.",
        "2. Take `argmax(z-)` at the saved first-divergence step as the negative-branch first token.",
        "3. Append that token and continue ordinary greedy decoding under `question + c-`.",
        "",
        "The Open-book and MICD texts shown below are the original saved answers for comparison. They are not newly generated continuations in this report.",
        "",
        "## Selection criterion",
        "",
        "The 29 cases come from all 150 clean-baseline examples and satisfy:",
        "",
        "- Open-book and MICD first differ at step 0;",
        "- the difference is a token divergence;",
        "- `abs(-z- contribution) > abs(z0 contribution)` for the Open/MICD candidate-token pair.",
        "",
        "At alpha=1:",
        "",
        "```text",
        "MICD(m) - MICD(o)",
        "= [z+(m)-z+(o)] + [z0(m)-z0(o)] + [-z-(m)+z-(o)]",
        "```",
        "",
        f"Selected cases: **{len(rows)}**",
        "",
        "## Aggregate summary",
        "",
        "| Quantity | Count |",
        "|---|---:|",
        f"| Negative branch normal answering | {negative_behavior['normal_answering']} |",
        f"| Negative branch refusal-like | {negative_behavior['refusal_like']} |",
        f"| Open-book continuation normal answering | {open_behavior['normal_answering']} |",
        f"| Open-book continuation refusal-like | {open_behavior['refusal_like']} |",
        f"| Negative branch same as saved MICD | {comparisons['same_as_micd']} |",
        f"| Negative/MICD behavior difference | {comparisons['behavior_difference']} |",
        f"| Negative/MICD answer content difference | {comparisons['answer_content_difference']} |",
        "",
        "### Open-book versus negative-branch continuation",
        "",
        "Both texts below start from the already selected token at the same step-0 divergence. The Open-book continuation comes from the preserved historical paired diagnostic; the negative continuation comes from the corrected `z-` branch diagnostic.",
        "",
        "| Comparison | Count |",
        "|---|---:|",
        f"| Same continuation | {branch_comparisons['same_continuation']} |",
        f"| Open-book answers, negative branch refuses | {branch_comparisons['open_answer_negative_refusal']} |",
        f"| Open-book refuses, negative branch answers | {branch_comparisons['open_refusal_negative_answer']} |",
        f"| Both answer, content differs | {branch_comparisons['both_answering_content_difference']} |",
        f"| Both refuse, wording differs | {branch_comparisons['both_refusal_content_difference']} |",
        "",
        "## Content patterns in the negative branch",
        "",
        "The following is a conservative manual content coding of the saved negative-branch continuation. It is descriptive, not a new model-based evaluation.",
        "",
        "| Pattern | Count | Interpretation |",
        "|---|---:|---|",
        f"| `context_not_found` | {pattern_counts['context_not_found']} | The branch explicitly says the context does not mention or provide the answer. |",
        f"| `unsupported_wrong_answer` | {pattern_counts['unsupported_wrong_answer']} | The branch continues answering but gives a clearly wrong or conflicting answer. |",
        f"| `partial_or_semantic_mismatch` | {pattern_counts['partial_or_semantic_mismatch']} | The branch is related, but incomplete, too broad, or not an exact semantic match. |",
        f"| `correct_or_compatible` | {pattern_counts['correct_or_compatible']} | The branch is compatible with the gold answer. |",
        "",
        "The two main negative-branch effects are therefore: (1) explicitly declining because the answer is not found in the negative context, and (2) continuing with an unsupported or incorrect answer. The latter is not the same as a refusal: it supplies content, but the content conflicts with the question's gold answer.",
        "",
        "## Case-by-case analysis",
        "",
    ]
    for number, row in enumerate(rows, start=1):
        negative = row["negative_branch_answer"]
        micd = row["micd_answer"]
        pattern = patterns[row["example_id"]]
        open_continuation = paired[row["example_id"]]["open_answer"]
        lines += [
            f"### {number}. {row['example_id']}",
            "",
            f"**Question:** {row['question']}",
            "",
            f"**Gold answers:** {row['gold_answers']}",
            f"**Negative-branch pattern:** `{pattern['pattern']}` — {pattern['pattern_description']}",
            f"**Negative example:** {code(row['negative_example_id'])} — {row['negative_question']}",
            "",
            "#### First-step evidence",
            "",
            "| Quantity | Value |",
            "|---|---|",
            f"| Open-book first token | {code(row['open_first_token'])} |",
            f"| MICD first token | {code(row['micd_first_token'])} |",
            f"| Negative branch first token: argmax(z-) | {code(row['negative_first_token'])} (id {row['negative_first_token_id']}) |",
            f"| z- score on negative first token | {row['negative_first_token_zminus']} |",
            f"| z- score on Open-book token | {row['zminus_score_on_open_token']} |",
            f"| z- score on MICD token | {row['zminus_score_on_micd_token']} |",
            "",
            "#### Original saved answers",
            "",
            "**Open-book:**",
            "",
            block(row["open_answer"]),
            "",
            "**MICD:**",
            "",
            block(micd),
            "",
            "#### Paired continuation from the divergence step",
            "",
            "The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.",
            "",
            "**Open-book continuation:**",
            "",
            block(open_continuation),
            "",
            f"Behavior: **{behavior(open_continuation)}**; termination: **{paired[row['example_id']]['open_termination']}**; length: **{paired[row['example_id']]['open_generation_length']} tokens**.",
            "",
            "#### Negative-branch continuation",
            "",
            f"Behavior: **{behavior(negative)}**; content pattern: **{pattern['pattern']}**; termination: **{row['negative_termination']}**; length: **{row['negative_generation_length']} tokens**.",
            "",
            block(negative),
            "",
            f"Comparison: **{branch_comparison(open_continuation, negative)}**.",
            "",
            f"Comparison with saved MICD: **{comparison(negative, micd)}**.",
            "",
            "---",
            "",
        ]
    OUTPUT.write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"rows": len(rows), "output": str(OUTPUT)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
