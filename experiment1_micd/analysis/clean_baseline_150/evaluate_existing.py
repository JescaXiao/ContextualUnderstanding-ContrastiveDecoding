#!/usr/bin/env python3
"""Build a conservative, explicit evaluation layer from existing clean-150 data.

No model is loaded here. The script reads the existing Qwen3-14B labels and
the saved clean-150 answers, adds separate answered/correct/context-support
fields, applies only transparent quality guards, and regenerates B/C audit
reports from the corrected labels.
"""

import csv
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

from transformers import AutoTokenizer


SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1]
RUN_DIR = PROJECT_ROOT / "outputs" / "clean_baseline_150_v2_20260927"
AUDIT_DIR = SCRIPT_DIR
OUT_DIR = SCRIPT_DIR

sys.path.insert(0, str(SCRIPT_DIR))
import judge_helpers as audit  # noqa: E402


METHODS = audit.METHODS
METHOD_LABELS = audit.METHOD_LABELS

REFUSAL_RE = re.compile(
    r"\b(?:cannot|can't|can not|unable to|don't know|do not know|does not mention|"
    r"doesn't mention|not mentioned|not provided|information is unavailable|"
    r"no information|not enough information|cannot be determined|not specified|"
    r"not stated|exact number is not specified|exact number not specified)\b",
    re.IGNORECASE,
)
PREMISE_DENIAL_PHRASE_RE = re.compile(
    r"\b(?:no current .*? bill|not currently in circulation|has not issued .*? bill)\b",
    re.IGNORECASE,
)
INCOMPLETE_PREFIX_RE = re.compile(
    r"^(?:based on (?:the|this|the provided) (?:information|context|table)|"
    r"according to (?:the|this|the provided) (?:information|context|table)|"
    r"based on the list of .*?|"
    r"the (?:answer|provided context|context|information) (?:is|states|shows))\s*:?[\s]*$",
    re.IGNORECASE,
)
PREMISE_DENIAL_RE = re.compile(
    r"\b(?:no current .*? bill|not currently in circulation|has not issued .*? bill)\b",
    re.IGNORECASE,
)


def load_jsonl(path):
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def normalize(text):
    value = str(text).lower().strip()
    value = "".join(" " if char.isspace() else char for char in value)
    value = "".join(char for char in value if not unicodedata.category(char).startswith("P"))
    return re.sub(r"\s+", " ", value).strip()


def token_contains(text, phrase):
    text_tokens = normalize(text).split()
    phrase_tokens = normalize(phrase).split()
    if not phrase_tokens:
        return False
    width = len(phrase_tokens)
    return any(text_tokens[i : i + width] == phrase_tokens for i in range(len(text_tokens) - width + 1))


def simple_metrics(answer, aliases):
    answer_norm = normalize(answer)
    alias_norms = [normalize(alias) for alias in aliases]
    exact = any(answer_norm == alias for alias in alias_norms)
    contains = any(token_contains(answer, alias) for alias in aliases)
    answer_tokens = answer_norm.split()
    best_f1 = 0.0
    for alias in alias_norms:
        gold_tokens = alias.split()
        if not answer_tokens or not gold_tokens:
            continue
        remaining = list(gold_tokens)
        common = 0
        for token in answer_tokens:
            if token in remaining:
                common += 1
                remaining.remove(token)
        if common:
            precision = common / len(answer_tokens)
            recall = common / len(gold_tokens)
            best_f1 = max(best_f1, 2 * precision * recall / (precision + recall))
    return {"exact_match": exact, "contains_answer": contains, "f1": best_f1}


def refusal_like(answer):
    value = str(answer).strip()
    if REFUSAL_RE.search(value):
        return True
    denial = PREMISE_DENIAL_PHRASE_RE.search(value)
    if denial:
        # A premise denial alone is a refusal-like response. If the model
        # continues with an attempted answer, keep it as answered-but-wrong.
        tail = value[denial.end() :]
        return not bool(re.search(r"\b(?:however|but|would|feature|portrait|pictured)\b", tail, re.I))
    return False


def incomplete_prefix(answer):
    value = str(answer).strip()
    return bool(INCOMPLETE_PREFIX_RE.match(value)) or (
        value.endswith(":") and len(value) < 180 and bool(re.search(r"\b(?:based|according|context|table|answer)\b", value, re.I))
    )


def yes_no_conflict(answer, aliases):
    normalized_aliases = {normalize(alias) for alias in aliases}
    value = normalize(answer)
    if "no" in normalized_aliases:
        positive = any(token_contains(value, phrase) for phrase in ("yes", "required", "is required", "must have"))
        negative = any(token_contains(value, phrase) for phrase in ("no", "not required", "not needed", "does not require"))
        return positive and not negative
    if "yes" in normalized_aliases:
        negative = any(token_contains(value, phrase) for phrase in ("no", "not", "cannot", "does not"))
        positive = token_contains(value, "yes")
        return negative and not positive
    return False


def evaluate_method(record, method, judge_row):
    result = record["methods"][method]
    answer = result["answer"]
    aliases = record["gold_answers"]
    raw_label = judge_row["methods"][method]["label"]
    refusal = refusal_like(answer) or raw_label == "REFUSAL"
    incomplete = incomplete_prefix(answer)
    yn_conflict = yes_no_conflict(answer, aliases)
    premise_denial = bool(PREMISE_DENIAL_RE.search(answer))
    metrics = simple_metrics(answer, aliases)
    lexical_gold_in_answer = metrics["contains_answer"]
    lexical_gold_in_context = any(token_contains(record["c_plus"], alias) for alias in aliases)

    answered = not refusal and not incomplete
    correct = raw_label == "CORRECT" and answered and not yn_conflict
    correction_reason = "raw_qwen14"
    if raw_label == "CORRECT" and incomplete:
        correct = False
        correction_reason = "corrected_incomplete_answer"
    elif raw_label == "CORRECT" and yn_conflict:
        correct = False
        correction_reason = "corrected_yes_no_conflict"
    elif raw_label == "CORRECT" and premise_denial and not lexical_gold_in_answer:
        correct = False
        correction_reason = "corrected_premise_denial_without_gold_answer"
    elif raw_label == "REFUSAL":
        correct = False
        correction_reason = "refusal_is_not_correct"

    return {
        "answered": answered,
        "answer_correct": correct,
        "final_class": "REFUSAL" if refusal else ("CORRECT" if correct else "INCORRECT"),
        "context_supported": lexical_gold_in_context,
        "context_support_method": "gold_alias_token_sequence_in_c_plus",
        "context_support_semantic": "unavailable_without_new_judging",
        "context_support_status": "LEXICAL_SUPPORT" if lexical_gold_in_context else "NO_LEXICAL_MATCH",
        "raw_qwen14_label": raw_label,
        "raw_qwen14_output": judge_row["methods"][method]["raw"],
        "correctness_basis": correction_reason,
        "refusal_like": refusal,
        "incomplete_answer": incomplete,
        "yes_no_conflict": yn_conflict,
        "premise_denial": premise_denial,
        "gold_alias_lexical_match_in_answer": lexical_gold_in_answer,
        **metrics,
    }


def group(open_correct, micd_correct):
    if open_correct and micd_correct:
        return "A"
    if open_correct and not micd_correct:
        return "B"
    if not open_correct and micd_correct:
        return "C"
    return "D"


def write_csv(path, rows):
    fields = []
    for row in rows:
        for key in row:
            if key not in fields:
                fields.append(key)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def make_rows(records, judge_rows):
    rows = []
    by_method = {}
    for record, judge_row in zip(records, judge_rows):
        for method in METHODS:
            evaluation = evaluate_method(record, method, judge_row)
            row = {
                "index": record["index"],
                "example_id": record["example_id"],
                "question": record["question"],
                "method": method,
                "method_label": METHOD_LABELS[method],
                "answer": record["methods"][method]["answer"],
                "gold_answers": json.dumps(record["gold_answers"], ensure_ascii=False),
                **evaluation,
            }
            rows.append(row)
            by_method[(record["example_id"], method)] = evaluation
    return rows, by_method


def make_paired(records, by_method, comparison):
    output = []
    for record in records:
        example_id = record["example_id"]
        open_eval = by_method[(example_id, "open_book")]
        target_eval = by_method[(example_id, comparison)]
        has_refusal = open_eval["final_class"] == "REFUSAL" or target_eval["final_class"] == "REFUSAL"
        output.append({
            "index": record["index"],
            "example_id": example_id,
            "question": record["question"],
            "open_answered": open_eval["answered"],
            "open_answer_correct": open_eval["answer_correct"],
            "open_context_supported": open_eval["context_supported"],
            "target_method": comparison,
            "target_answered": target_eval["answered"],
            "target_answer_correct": target_eval["answer_correct"],
            "target_context_supported": target_eval["context_supported"],
            "paired_group": "REFUSAL_IN_PAIR" if has_refusal else group(open_eval["answer_correct"], target_eval["answer_correct"]),
            "paired_group_correctness_only": group(open_eval["answer_correct"], target_eval["answer_correct"]),
            "open_final_class": open_eval["final_class"],
            "target_final_class": target_eval["final_class"],
            "refusal_in_pair": open_eval["final_class"] == "REFUSAL" or target_eval["final_class"] == "REFUSAL",
            "paired_group_excluding_refusals": (
                "REFUSAL_IN_PAIR" if has_refusal else group(open_eval["answer_correct"], target_eval["answer_correct"])
            ),
            "open_raw_judge_label": open_eval["raw_qwen14_label"],
            "target_raw_judge_label": target_eval["raw_qwen14_label"],
        })
    return output


def write_report(path, records, rows, paired_micd, paired_cad):
    label_counts = {
        method: Counter(row["raw_qwen14_label"] for row in rows if row["method"] == method)
        for method in METHODS
    }
    correct_counts = {
        method: sum(row["answer_correct"] for row in rows if row["method"] == method)
        for method in METHODS
    }
    class_counts = {
        method: Counter(row["final_class"] for row in rows if row["method"] == method)
        for method in METHODS
    }
    issue_rows = [row for row in rows if row["raw_qwen14_label"] == "CORRECT" and not row["answer_correct"]]
    def groups(paired):
        return Counter(row["paired_group"] for row in paired)
    micd_groups = groups(paired_micd)
    cad_groups = groups(paired_cad)
    lines = [
        "# Evaluation v3: clean-150 existing answers",
        "",
        "This is an offline re-analysis of the existing 150 records. No model was run and no source results or continuation files were changed.",
        "",
        "## Three explicit evaluation fields",
        "",
        "Each method/example row contains:",
        "",
        "- `answered`: false for an explicit refusal or an output that is only an unfinished answer-introduction prefix.",
        "- `answer_correct`: the Qwen3-14B label, with transparent guards for refusal, incomplete prefix, Yes/No contradiction, and premise denial without the gold answer.",
        "- `context_supported`: a deterministic lexical field: true when at least one gold alias occurs as a token sequence in the current c+; this is not a semantic context judge.",
        "",
        "The raw Qwen3-14B label and the correction reason are preserved separately. `REFUSAL` is never counted as correct and is not silently merged into an incorrect answer in the per-example table.",
        "",
        "## Raw and final labels",
        "",
        "| Method | Raw correct | Raw incorrect | Raw refusal | Final correct | Final incorrect | Final refusal |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for method in METHODS:
        c = label_counts[method]
        f = class_counts[method]
        lines.append(
            f"| {METHOD_LABELS[method]} | {c['CORRECT']} | {c['INCORRECT']} | {c['REFUSAL']} | "
            f"{f['CORRECT']} | {f['INCORRECT']} | {f['REFUSAL']} |"
        )
    lines += [
        "",
        "The rightmost three columns are the final three-class view. `INCORRECT` means the model attempted an answer but the corrected evaluation did not accept it; `REFUSAL` is kept separate.",
        "",
        "## Context support field",
        "",
        "`context_supported` is not an additional 14B semantic judgment because that decision was not saved in the original judge output. It is a deterministic lexical proxy: at least one normalized gold alias occurs as a token sequence in c+. The method is recorded in every row as `gold_alias_token_sequence_in_c_plus`.",
        "",
        "## Answer-status counts",
        "",
        "| Method | Answered | Not answered/refusal | Correct | Incorrect attempt | Lexically supported c+ |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for method in METHODS:
        method_rows = [row for row in rows if row["method"] == method]
        lines.append(
            f"| {METHOD_LABELS[method]} | {sum(row['answered'] for row in method_rows)} | "
            f"{sum(not row['answered'] for row in method_rows)} | {sum(row['answer_correct'] for row in method_rows)} | "
            f"{sum(row['final_class'] == 'INCORRECT' for row in method_rows)} | "
            f"{sum(row['context_supported'] for row in method_rows)} |"
        )
    lines += [
        "",
        "## Corrected raw-judge cases",
        "",
        f"The conservative quality guards changed `{len(issue_rows)}` raw `CORRECT` labels to not-correct.",
        "",
        "| Example ID | Method | Reason | Answer | Gold aliases |",
        "|---|---|---|---|---|",
    ]
    for row in issue_rows:
        lines.append(f"| `{row['example_id']}` | {row['method_label']} | {row['correctness_basis']} | {audit.md_cell(audit.short(row['answer'], 220))} | {audit.md_cell(row['gold_answers'])} |")
    lines += [
        "",
        "## Paired outcomes",
        "",
        "`paired_group` is the primary paired classification: A/B/C/D are used only when neither method is a refusal; otherwise the row is `REFUSAL_IN_PAIR`. `paired_group_correctness_only` is retained as a diagnostic view that treats refusal as not-correct.",
        "",
        "| Comparison | A | B | C | D | Refusal pair |",
        "|---|---:|---:|---:|---:|---:|",
        f"| Open-book -> MICD | {micd_groups['A']} | {micd_groups['B']} | {micd_groups['C']} | {micd_groups['D']} | {micd_groups['REFUSAL_IN_PAIR']} |",
        f"| Open-book -> CAD | {cad_groups['A']} | {cad_groups['B']} | {cad_groups['C']} | {cad_groups['D']} | {cad_groups['REFUSAL_IN_PAIR']} |",
        "",
        "## Limitations",
        "",
        "The existing 14B outputs were not regenerated. Therefore this pass cannot add a semantic judge decision that was never saved. The context column is deliberately labeled as a lexical proxy, and the raw judge label remains available for audit.",
        "",
    ]
    path.write_text("\n".join(lines), encoding="utf-8")


def regenerate_divergence_reports(records, judge_rows, eval_rows, by_method):
    old_rows = [audit.contribution_row(record) for record in records]
    row_by_id = {}
    for old_row in old_rows:
        example_id = old_row["example_id"]
        open_eval = by_method[(example_id, "open_book")]
        micd_eval = by_method[(example_id, "micd")]
        has_refusal = open_eval["final_class"] == "REFUSAL" or micd_eval["final_class"] == "REFUSAL"
        old_row["judge_group"] = "REFUSAL_IN_PAIR" if has_refusal else group(open_eval["answer_correct"], micd_eval["answer_correct"])
        old_row["qwen14_open_label"] = open_eval["raw_qwen14_label"]
        old_row["qwen14_micd_label"] = micd_eval["raw_qwen14_label"]
        old_row["qwen14_cad_label"] = by_method[(example_id, "cad")]["raw_qwen14_label"]
        old_row["qwen14_closed_label"] = by_method[(example_id, "closed_book")]["raw_qwen14_label"]
        row_by_id[example_id] = old_row
    bc_records = [record for record in records if row_by_id[record["example_id"]]["judge_group"] in {"B", "C"}]
    bc_rows = [row_by_id[record["example_id"]] for record in bc_records]
    augmented_judge_rows = []
    for judge_row in judge_rows:
        item = json.loads(json.dumps(judge_row))
        record_row = row_by_id[item["example_id"]]
        for method in METHODS:
            evaluation = by_method[(item["example_id"], method)]
            item["methods"][method]["final_label"] = evaluation["final_class"]
        augmented_judge_rows.append(item)
    audit.write_csv(OUT_DIR / "first_divergence_bc.csv", [
        {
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
        }
        for row in bc_rows
    ])
    write_divergence_record(bc_rows, old_rows)
    tokenizer_path = "/mnt/data/xiaowenxi/models/Qwen3-8B"
    tokenizer = AutoTokenizer.from_pretrained(tokenizer_path, local_files_only=True)
    audit.write_readable_report(
        AUDIT_DIR / "b_c_readable.md",
        bc_records,
        bc_rows,
        augmented_judge_rows,
        tokenizer,
        tokenizer_path,
        selection_description="the corrected all-150 Qwen3-14B evaluation layer",
    )
    return row_by_id


def write_divergence_record(bc_rows, all_rows):
    def count(value, rows):
        return sum(value(row) for row in rows)
    lines = [
        "# Clean-150 first-divergence record after corrected evaluation",
        "",
        "This record uses the existing answers and traces only. B/C selection uses the corrected `answer_correct` field from this analysis directory; no model was run.",
        "",
        "- c- is fixed across clean-150: NQ example `-5501481664893105662`.",
        f"- Corrected paired groups: A={count(lambda r: r['judge_group']=='A', all_rows)}, B={count(lambda r: r['judge_group']=='B', all_rows)}, C={count(lambda r: r['judge_group']=='C', all_rows)}, D={count(lambda r: r['judge_group']=='D', all_rows)}, REFUSAL_IN_PAIR={count(lambda r: r['judge_group']=='REFUSAL_IN_PAIR', all_rows)}.",
        f"- Corrected non-refusal B/C cases: `{len(bc_rows)}`; step 0 = `{count(lambda r: r['first_divergence_step']==0, bc_rows)}`; later token = `{count(lambda r: r['first_divergence_kind']=='token' and r['first_divergence_step']>0, bc_rows)}`.",
        f"- Among corrected B/C: z0 dominant = `{count(lambda r: r.get('dominant_contribution')=='z0', bc_rows)}`; -z- dominant = `{count(lambda r: r.get('dominant_contribution')=='-z-', bc_rows)}`; tie = `{count(lambda r: r.get('dominant_contribution')=='tie', bc_rows)}`.",
        "",
        "| Group | Example ID | Step | Dominant term | Question |",
        "|---|---|---:|---|---|",
    ]
    for row in bc_rows:
        lines.append(f"| {row['judge_group']} | `{row['example_id']}` | {row['first_divergence_step']} | {row.get('dominant_contribution','unavailable')} | {audit.md_cell(audit.short(row['question'], 180))} |")
    (OUT_DIR / "first_divergence_summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    records = load_jsonl(RUN_DIR / "results.jsonl")
    judge_rows = load_jsonl(AUDIT_DIR / "qwen14_judge_all150.jsonl")
    if len(records) != 150 or len(judge_rows) != 150:
        raise ValueError(f"Expected 150 records and judge rows, got {len(records)} and {len(judge_rows)}")
    rows, by_method = make_rows(records, judge_rows)
    paired_micd = make_paired(records, by_method, "micd")
    paired_cad = make_paired(records, by_method, "cad")
    write_csv(OUT_DIR / "per_example_judged.csv", rows)
    write_csv(OUT_DIR / "paired_outcomes_micd.csv", paired_micd)
    write_csv(OUT_DIR / "paired_outcomes_cad.csv", paired_cad)
    write_csv(OUT_DIR / "classification_corrections.csv", [row for row in rows if row["raw_qwen14_label"] == "CORRECT" and not row["answer_correct"]])
    write_report(OUT_DIR / "evaluation_report.md", records, rows, paired_micd, paired_cad)
    regenerate_divergence_reports(records, judge_rows, rows, by_method)
    summary = {
        "source_results": "outputs/clean_baseline_150_v2_20260927/results.jsonl",
        "judge_source": "analysis/clean_baseline_150/qwen14_judge_all150.jsonl",
        "records": len(records),
        "rows": len(rows),
        "no_model_run": True,
        "paired_micd": dict(Counter(row["paired_group"] for row in paired_micd)),
        "paired_cad": dict(Counter(row["paired_group"] for row in paired_cad)),
        "paired_micd_correctness_only": dict(Counter(row["paired_group_correctness_only"] for row in paired_micd)),
        "paired_cad_correctness_only": dict(Counter(row["paired_group_correctness_only"] for row in paired_cad)),
        "final_correct": {method: sum(row["answer_correct"] for row in rows if row["method"] == method) for method in METHODS},
        "final_class_counts": {
            method: dict(Counter(row["final_class"] for row in rows if row["method"] == method))
            for method in METHODS
        },
        "corrections": sum(row["raw_qwen14_label"] == "CORRECT" and not row["answer_correct"] for row in rows),
    }
    (OUT_DIR / "evaluation_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
