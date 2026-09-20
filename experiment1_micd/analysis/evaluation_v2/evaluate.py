#!/usr/bin/env python3
"""Recompute a shared contains-answer evaluator from completed result files."""

import csv
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
METHODS = ("closed_book", "open_book", "cad", "micd")
EXPERIMENTS = {
    "experiment1_fixed_cminus": ROOT / "outputs/experiment1_formal_20260915/results.jsonl",
    "experiment2_random_cminus": ROOT / "outputs/experiment2_random_cminus_20260916/results.jsonl",
}


def shared_contains(answer, aliases):
    """Exactly the original Experiment 1 run.py rule."""
    answer = str(answer).lower()
    return any(str(alias).lower() in answer for alias in aliases)


def normalize(text):
    text = str(text).lower().strip()
    text = re.sub(r"\s+", " ", text)
    return re.sub(r"[^\w\s]", "", text).strip()


def normalized_em(answer, aliases):
    value = normalize(answer)
    return any(value == normalize(alias) for alias in aliases)


def outcome(open_ok, method_ok):
    if open_ok and method_ok:
        return "A_open_correct_method_correct"
    if open_ok and not method_ok:
        return "B_open_correct_method_wrong"
    if not open_ok and method_ok:
        return "C_open_wrong_method_correct"
    return "D_open_wrong_method_wrong"


def load(path):
    with path.open(encoding="utf-8") as f:
        return [json.loads(line) for line in f]


def main():
    out = ROOT / "analysis/evaluation_v2"
    out.mkdir(parents=True, exist_ok=True)
    experiments = {name: load(path) for name, path in EXPERIMENTS.items()}
    per_example = []
    micd_pairs = []
    cad_pairs = []
    conversion_rows = []
    report = ["# Evaluation v2: shared contains-answer analysis", "", "## Evaluator definitions", "",
              "Primary evaluator: the exact Experiment 1 `run.py` rule: `any(alias.lower() in answer.lower() for alias in gold_answers)`. It is case-insensitive substring matching only; it does not remove punctuation, normalize whitespace, tokenize, or require a word boundary.",
              "", "Experiment 2's stored `contains_answer` used a different rule in `experiment2_random_cminus.py`: lowercase, strip, collapse whitespace, remove Unicode punctuation, then substring matching. The primary counts below recompute both experiments with the Experiment 1 rule.", ""]
    for name, rows in experiments.items():
        for row in rows:
            values = {m: shared_contains(row["methods"][m]["answer"], row["gold_answers"]) for m in METHODS}
            em_values = {m: normalized_em(row["methods"][m]["answer"], row["gold_answers"]) for m in METHODS}
            stored = {m: row["methods"][m] for m in METHODS}
            base = {"experiment": name, "index": row["index"], "source_example_index": row.get("source_example_index"),
                    "example_id": row["example_id"], "question": row["question"],
                    "gold_answers": json.dumps(row["gold_answers"], ensure_ascii=False),
                    "open_book_answer": stored["open_book"]["answer"], "cad_answer": stored["cad"]["answer"], "micd_answer": stored["micd"]["answer"],
                    "open_book_contains_v2": values["open_book"], "cad_contains_v2": values["cad"], "micd_contains_v2": values["micd"],
                    "open_book_normalized_em": em_values["open_book"], "cad_normalized_em": em_values["cad"], "micd_normalized_em": em_values["micd"],
                    "stored_open_book_contains": stored["open_book"].get("contains_answer"), "stored_cad_contains": stored["cad"].get("contains_answer"), "stored_micd_contains": stored["micd"].get("contains_answer"),
                    "stored_open_book_exact_match": stored["open_book"].get("exact_match"), "stored_cad_exact_match": stored["cad"].get("exact_match"), "stored_micd_exact_match": stored["micd"].get("exact_match")}
            per_example.append(base)
            micd = {"experiment": name, "index": row["index"], "source_example_index": row.get("source_example_index"), "example_id": row["example_id"],
                    "open_correct_v2": values["open_book"], "micd_correct_v2": values["micd"], "outcome": outcome(values["open_book"], values["micd"]),
                    "open_answer": stored["open_book"]["answer"], "method_answer": stored["micd"]["answer"]}
            cad = {"experiment": name, "index": row["index"], "source_example_index": row.get("source_example_index"), "example_id": row["example_id"],
                   "open_correct_v2": values["open_book"], "cad_correct_v2": values["cad"], "outcome": outcome(values["open_book"], values["cad"]),
                   "open_answer": stored["open_book"]["answer"], "method_answer": stored["cad"]["answer"]}
            micd_pairs.append(micd); cad_pairs.append(cad)
            for m in METHODS:
                if not em_values[m] and values[m]:
                    conversion_rows.append({"experiment": name, "index": row["index"], "example_id": row["example_id"], "method": m, "question": row["question"], "gold_answers": json.dumps(row["gold_answers"], ensure_ascii=False), "answer": stored[m]["answer"], "stored_contains_answer": stored[m].get("contains_answer"), "stored_exact_match": stored[m].get("exact_match")})

    def write(name, rows):
        path = out / name
        fields = list(rows[0]) if rows else []
        with path.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields); writer.writeheader(); writer.writerows(rows)

    write("per_example_correctness.csv", per_example)
    write("paired_outcomes_micd.csv", micd_pairs)
    write("paired_outcomes_cad.csv", cad_pairs)
    write("em_to_contains_conversions.csv", conversion_rows)

    for name, rows in experiments.items():
        p = [x for x in micd_pairs if x["experiment"] == name]
        c = [x for x in cad_pairs if x["experiment"] == name]
        report.append(f"## {name}\n")
        report.append(f"Records: {len(rows)}.")
        report.append("Unified contains-answer totals: " + ", ".join(f"{m}={sum(shared_contains(r['methods'][m]['answer'], r['gold_answers']) for r in rows)}" for m in METHODS) + ".")
        report.append("Normalized exact-match totals: " + ", ".join(f"{m}={sum(normalized_em(r['methods'][m]['answer'], r['gold_answers']) for r in rows)}" for m in METHODS) + ".")
        report.append("MICD outcomes: " + ", ".join(f"{k}={v}" for k,v in Counter(x["outcome"] for x in p).items()) + ".")
        report.append("CAD outcomes: " + ", ".join(f"{k}={v}" for k,v in Counter(x["outcome"] for x in c).items()) + ".\n")
        for metric in ("contains_answer", "exact_match"):
            stored_counts = {m: sum(bool(r["methods"][m].get(metric)) for r in rows) for m in METHODS}
            report.append(f"Stored `{metric}` totals: " + ", ".join(f"{m}={v}" for m,v in stored_counts.items()) + ".")
        report.append("")
    report += ["## Evaluation risks observed in code", "", "- Complete-sentence predictions can be marked correct when an answer alias occurs anywhere as a substring.", "- Punctuation, whitespace boundaries, numeric boundaries, and alias ambiguity are not handled by the original Experiment 1 evaluator.", "- A short alias can match a longer unrelated string; this is a possible false positive, not a claim that every observed match is wrong.", "- Experiment 2's stored contains field is not the same evaluator as Experiment 1's stored field because it additionally strips punctuation and normalizes whitespace.", "", "## Assessment", "", "For the current Experiment 1 generation style, the shared contains-answer rule is more usable as a primary descriptive correctness signal than strict normalized exact match because many predictions are explanatory complete sentences containing the short alias. It remains a substring heuristic and should be reported with its limitations; it is not a clean exact-answer metric.", ""]
    (out / "evaluation_report.md").write_text("\n".join(report), encoding="utf-8")
    print(json.dumps({"output_dir": str(out), "records": {k: len(v) for k,v in experiments.items()}, "conversion_rows": len(conversion_rows)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
