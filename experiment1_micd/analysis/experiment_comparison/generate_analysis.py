#!/usr/bin/env python3
"""Read-only descriptive comparison of completed Experiment 1 and 2 outputs."""

import csv
import json
import re
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
EXP = {
    "experiment1_fixed_cminus": ROOT / "outputs/experiment1_formal_20260915",
    "experiment2_random_cminus": ROOT / "outputs/experiment2_random_cminus_20260916",
}
METHODS = ("closed_book", "open_book", "cad", "micd")


def norm(text):
    text = str(text).lower().strip()
    text = re.sub(r"\s+", " ", text)
    text = "".join(ch for ch in text if not unicodedata.category(ch).startswith("P"))
    return re.sub(r"\s+", " ", text).strip()


def normalized_em(answer, aliases):
    answer = norm(answer)
    return any(answer == norm(alias) for alias in aliases)


def load_experiment(name, directory):
    with (directory / "results.jsonl").open(encoding="utf-8") as f:
        rows = [json.loads(line) for line in f]
    for row in rows:
        for method in METHODS:
            row["methods"][method]["normalized_em_analysis"] = normalized_em(
                row["methods"][method]["answer"], row["gold_answers"]
            )
    return {"name": name, "directory": directory, "rows": rows}


def classification(a, b):
    if a and b:
        return "A_correct_correct"
    if a and not b:
        return "B_open_correct_micd_wrong"
    if not a and b:
        return "C_open_wrong_micd_correct"
    return "D_wrong_wrong"


def first_divergence(row, left="open_book", right="micd"):
    a = row["methods"][left]["generated_ids"]
    b = row["methods"][right]["generated_ids"]
    for step in range(min(len(a), len(b))):
        if a[step] != b[step]:
            return step
    return None


def json_compact(value):
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"))


def gold_probabilities(data, step):
    aliases = data.get("gold_aliases", [])
    if not aliases:
        return {}
    result = {}
    for key, values in aliases[0].get("probabilities", {}).items():
        if step < len(values) and values[step] is not None:
            result[key] = values[step].get("probability")
    return result


def topk_value(data, distribution, step, token_id):
    item = data.get("topk", {}).get(distribution, [])
    if step >= len(item):
        return {}
    entry = item[step]
    for pos, candidate in enumerate(entry.get("token_ids", [])):
        if int(candidate) == int(token_id):
            result = {"probability": entry.get("probabilities", [None] * len(entry["token_ids"]))[pos]}
            scores = entry.get("scores")
            result["score"] = scores[pos] if scores is not None else None
            result["token"] = entry.get("tokens", [None] * len(entry["token_ids"]))[pos]
            return result
    return {}


def npz_distribution(npz, step, name, alpha=1.0):
    z0, zp, zm = npz["z0"][step], npz["zp"][step], npz["zm"][step]
    return {"z0": z0, "zp": zp, "zm": zm, "zp_minus_z0": zp - z0,
            "zp_minus_zm": zp - zm, "cad": (1 + alpha) * zp - alpha * z0,
            "micd": z0 + alpha * (zp - zm)}[name]


def npz_token_value(npz, step, name, token_id):
    values = npz_distribution(npz, step, name)
    shifted = values.astype(np.float64) - values.max()
    probs = np.exp(shifted); probs /= probs.sum()
    return {"score": float(values[token_id]), "probability": float(probs[token_id])}


def load_npz_for_case(experiment, row, method="micd"):
    path = row["methods"][method].get("trace_file")
    if not path:
        return None
    path = Path(path)
    if not path.is_absolute():
        path = experiment["directory"] / path
    if not path.exists():
        return None
    with np.load(path, allow_pickle=False) as data:
        return {key: data[key] for key in data.files}


def selected_at(row, method, step):
    data = row["methods"][method]
    if step >= len(data.get("selected_tokens", [])):
        return None
    return data["selected_tokens"][step]


def case_record(experiment, row, category):
    methods = row["methods"]
    divergence = first_divergence(row)
    detail = None
    if divergence is not None:
        npz = load_npz_for_case(experiment, row)
        detail = {"step": divergence, "open_token_id": row["methods"]["open_book"]["generated_ids"][divergence],
                  "micd_token_id": row["methods"]["micd"]["generated_ids"][divergence]}
        for offset in (-1, 0, 1):
            step = divergence + offset
            if step < 0 or step >= min(len(methods["open_book"]["generated_ids"]), len(methods["micd"]["generated_ids"])):
                continue
            item = {"step": step}
            for method in ("open_book", "micd"):
                token_id = methods[method]["generated_ids"][step]
                item[method] = {"token_id": token_id, "token": selected_at(row, method, step).get("token")}
                item[method]["gold_probabilities"] = gold_probabilities(methods[method], step)
                item[method]["cad"] = topk_value(methods[method], "cad", step, token_id)
                item[method]["micd"] = topk_value(methods[method], "micd", step, token_id)
                if npz is not None and step < npz["z0"].shape[0]:
                    for dist in ("z0", "zp", "zm", "zp_minus_z0", "zp_minus_zm", "cad", "micd"):
                        item[method][dist] = npz_token_value(npz, step, dist, token_id)
            detail.setdefault("nearby_steps", []).append(item)
    lengths = {m: len(methods[m]["generated_ids"]) for m in METHODS}
    return {"experiment": experiment["name"], "category": category, "index": row["index"],
            "source_example_index": row.get("source_example_index"), "example_id": row["example_id"],
            "question": row["question"], "gold_answers": json_compact(row["gold_answers"]),
            "open_book_answer": methods["open_book"]["answer"], "micd_answer": methods["micd"]["answer"],
            "cad_answer": methods["cad"]["answer"], "gold_ctx": row.get("gold_ctx", row.get("c_plus")),
            "c_minus": row.get("c_minus", row.get("negative_context")),
            "negative_example_id": row.get("negative_example_id"), "lengths": json_compact(lengths),
            "open_micd_first_divergence_step": divergence,
            "divergence_detail": json_compact(detail) if detail is not None else "unavailable"}


def write_csv(path, rows, fields):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader(); writer.writerows(rows)


def paired_rows(experiment):
    output = []
    for row in experiment["rows"]:
        em = {m: row["methods"][m]["normalized_em_analysis"] for m in METHODS}
        output.append({"experiment": experiment["name"], "index": row["index"], "source_example_index": row.get("source_example_index"), "example_id": row["example_id"],
                       "open_book_em": em["open_book"], "micd_em": em["micd"], "cad_em": em["cad"],
                       "recorded_open_book_exact_match": row["methods"]["open_book"].get("exact_match"),
                       "recorded_micd_exact_match": row["methods"]["micd"].get("exact_match"),
                       "recorded_cad_exact_match": row["methods"]["cad"].get("exact_match"),
                       "recorded_open_book_contains_answer": row["methods"]["open_book"].get("contains_answer"),
                       "recorded_micd_contains_answer": row["methods"]["micd"].get("contains_answer"),
                       "recorded_cad_contains_answer": row["methods"]["cad"].get("contains_answer"),
                       "open_micd_outcome": classification(em["open_book"], em["micd"]),
                       "open_cad_outcome": classification(em["open_book"], em["cad"]),
                       "open_book_answer": row["methods"]["open_book"]["answer"], "micd_answer": row["methods"]["micd"]["answer"], "cad_answer": row["methods"]["cad"]["answer"]})
    return output


def token_summary(experiment):
    groups = defaultdict(list)
    for row in experiment["rows"]:
        em_open = row["methods"]["open_book"]["normalized_em_analysis"]
        em_micd = row["methods"]["micd"]["normalized_em_analysis"]
        category = classification(em_open, em_micd)
        common = min(len(row["methods"]["open_book"]["generated_ids"]), len(row["methods"]["micd"]["generated_ids"]))
        for step in range(common):
            gold = gold_probabilities(row["methods"]["open_book"], step)
            micd_gold = gold_probabilities(row["methods"]["micd"], step)
            record = {"experiment": experiment["name"], "category": category, "step": step,
                      "gold_z0_probability": gold.get("z0"), "gold_zp_probability": gold.get("zp"),
                      "gold_zm_probability": gold.get("zm"), "gold_micd_probability": None,
                      "gold_probability_change_micd_minus_open": None,
                      "gold_zp_minus_z0_score": "unavailable", "gold_zp_minus_zm_score": "unavailable",
                      "first_divergence_here_count": 0, "aligned_step_count": 1,
                      "open_token_id": row["methods"]["open_book"]["generated_ids"][step],
                      "micd_token_id": row["methods"]["micd"]["generated_ids"][step]}
            # Experiment 1 NPZ supports exact raw distributions; Experiment 2 does not save raw logits.
            npz = load_npz_for_case(experiment, row)
            if npz is not None and step < npz["z0"].shape[0]:
                gold_ids = row["methods"]["micd"]["gold_aliases"][0].get("token_ids", [])
                if step < len(gold_ids):
                    gid = int(gold_ids[step])
                    micd_val = npz_token_value(npz, step, "micd", gid)
                    record["gold_micd_probability"] = micd_val["probability"]
                    record["gold_probability_change_micd_minus_open"] = (micd_val["probability"] - gold.get("zp")) if gold.get("zp") is not None else None
                    record["gold_zp_minus_z0_score"] = npz_token_value(npz, step, "zp_minus_z0", gid)["score"]
                    record["gold_zp_minus_zm_score"] = npz_token_value(npz, step, "zp_minus_zm", gid)["score"]
            elif step < len(row["methods"]["micd"]["generated_ids"]):
                gid = row["methods"]["micd"]["generated_ids"][step]
                available = topk_value(row["methods"]["micd"], "micd", step, gid)
                # This is probability for the selected token only when it is in stored top-k.
                record["selected_micd_probability_if_available"] = available.get("probability")
            if first_divergence(row) == step:
                record["first_divergence_here_count"] = 1
            groups[(experiment["name"], category)].append(record)
    output=[]
    for (ename, category), records in sorted(groups.items()):
        def avg(key):
            values=[r[key] for r in records if isinstance(r.get(key),(int,float))]
            return sum(values)/len(values) if values else "unavailable"
        output.append({"experiment":ename,"category":category,"sample_count":sum(1 for r in experiment["rows"] if classification(r["methods"]["open_book"]["normalized_em_analysis"],r["methods"]["micd"]["normalized_em_analysis"])==category),
                       "aligned_step_observations":len(records),"mean_gold_z0_probability":avg("gold_z0_probability"),
                       "mean_gold_zp_probability":avg("gold_zp_probability"),"mean_gold_zm_probability":avg("gold_zm_probability"),
                       "mean_gold_micd_probability":avg("gold_micd_probability"),"mean_micd_minus_open_gold_probability":avg("gold_probability_change_micd_minus_open"),
                       "mean_gold_zp_minus_z0_score":avg("gold_zp_minus_z0_score"),"mean_gold_zp_minus_zm_score":avg("gold_zp_minus_zm_score"),
                       "first_divergence_observations":sum(r["first_divergence_here_count"] for r in records)})
    return output


def main():
    out = ROOT / "analysis/experiment_comparison"
    out.mkdir(parents=True, exist_ok=True)
    experiments = [load_experiment(name, path) for name, path in EXP.items()]
    paired=[]; corrections=[]; regressions=[]; summaries=[]
    for experiment in experiments:
        paired.extend(paired_rows(experiment))
        for row in experiment["rows"]:
            em_open=row["methods"]["open_book"]["normalized_em_analysis"]
            em_micd=row["methods"]["micd"]["normalized_em_analysis"]
            category=classification(em_open,em_micd)
            if category in ("B_open_correct_micd_wrong","C_open_wrong_micd_correct"):
                (corrections if category.startswith("C") else regressions).append(case_record(experiment,row,category))
        summaries.extend(token_summary(experiment))
    paired_fields=["experiment","index","source_example_index","example_id","open_book_em","micd_em","cad_em",
                   "recorded_open_book_exact_match","recorded_micd_exact_match","recorded_cad_exact_match",
                   "recorded_open_book_contains_answer","recorded_micd_contains_answer","recorded_cad_contains_answer",
                   "open_micd_outcome","open_cad_outcome","open_book_answer","micd_answer","cad_answer"]
    case_fields=["experiment","category","index","source_example_index","example_id","question","gold_answers","open_book_answer","micd_answer","cad_answer","gold_ctx","c_minus","negative_example_id","lengths","open_micd_first_divergence_step","divergence_detail"]
    summary_fields=list(summaries[0]) if summaries else []
    write_csv(out/"paired_outcomes.csv",paired,paired_fields)
    write_csv(out/"correction_cases.csv",corrections,case_fields)
    write_csv(out/"regression_cases.csv",regressions,case_fields)
    write_csv(out/"token_level_summary.csv",summaries,summary_fields)
    report=[]
    report.append("# First descriptive analysis: Experiment 1 vs Experiment 2\n")
    report.append("This report uses only completed `results.jsonl`, available CSVs, and Experiment 1 trace NPZ files. It reports descriptive observations and does not claim a mechanism for MICD. Primary paired categories use normalized exact match recomputed from the stored answers and aliases; original per-record `exact_match` fields are retained but are not assumed to have identical definitions across experiments.\n")
    report.append("## Input structure\n")
    report.append("- Experiment 1: 300 records; no `token_analysis.csv`, `topk_analysis.csv`, or `metadata.json` was present. Full logits are available in per-method NPZ traces with z0/zp/zm and differences.")
    report.append("- Experiment 2: 100 records; token/top-k CSVs are present. No full-vocabulary logits were saved; z0/z+/z- raw score fields are unavailable where absent from results.")
    report.append("- Trajectory lengths differ by method in both datasets; all aligned token summaries use only `step < min(open_book_length, micd_length)`.\n")
    for experiment in experiments:
        report.append(f"## {experiment['name']}\n")
        counts=Counter(x["open_micd_outcome"] for x in paired_rows(experiment))
        cadcounts=Counter(x["open_cad_outcome"] for x in paired_rows(experiment))
        n=len(experiment["rows"])
        report.append(f"Sample count: {n}. MICD paired outcomes: " + ", ".join(f"{k}={counts[k]} ({counts[k]/n:.1%})" for k in ("A_correct_correct","B_open_correct_micd_wrong","C_open_wrong_micd_correct","D_wrong_wrong")) + ".")
        report.append("CAD paired outcomes: " + ", ".join(f"{k}={cadcounts[k]} ({cadcounts[k]/n:.1%})" for k in ("A_correct_correct","B_open_correct_micd_wrong","C_open_wrong_micd_correct","D_wrong_wrong")) + ".")
        report.append(f"Unique negative examples: {len({r.get('negative_example_id') for r in experiment['rows']})}; self-negative count: {sum(r.get('example_id')==r.get('negative_example_id') for r in experiment['rows'])}; c- equal c+ count: {sum(r.get('c_minus',r.get('negative_context'))==r.get('c_plus',r.get('gold_ctx')) for r in experiment['rows'])}.\n")
    report.append("## C/B cases\n")
    report.append(f"Correction cases (Open-book wrong -> MICD correct): {len(corrections)}. Regression cases (Open-book correct -> MICD wrong): {len(regressions)}.")
    for label, cases in (("Corrections", corrections),("Regressions",regressions)):
        report.append(f"\n### {label}\n")
        for case in cases:
            report.append(f"- {case['experiment']} index={case['index']} example_id={case['example_id']} question={case['question']} | open={case['open_book_answer']} | micd={case['micd_answer']} | cad={case['cad_answer']} | first divergence={case['open_micd_first_divergence_step']}")
    report.append("\n## Token-level observations\n")
    report.append("- Experiment 1 supports exact raw score/probability extraction from NPZ for z0, z+, z-, z+-z0, z+-z-, CAD, and MICD at aligned steps.")
    report.append("- Experiment 2 supports stored top-k probabilities and CAD/MICD top-k scores/probabilities, but not raw z0/z+/z- scores or full-vocabulary gold-token probabilities when the token is absent from stored top-k.")
    report.append("- The next useful comparison is the distribution of first Open-book/MICD token divergence by C versus B, together with gold-token probability changes where the underlying score data exists.")
    report.append("- These observations describe associations in the saved trajectories; they do not establish why MICD is effective.\n")
    report.append("## Questions not answerable from current files\n")
    report.append("- Experiment 2 raw z0/z+/z- score changes for arbitrary vocabulary tokens cannot be recovered because full logits were not saved.")
    report.append("- Experiment 2 exact gold-token probabilities for MICD/CAD cannot be guaranteed when the gold token is outside stored top-k.")
    report.append("- A causal explanation of a token choice cannot be established from top-k snapshots alone.")
    (out/"analysis_report.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    print(json.dumps({"output_dir":str(out),"paired":len(paired),"corrections":len(corrections),"regressions":len(regressions),"summary_rows":len(summaries)},ensure_ascii=False,indent=2))


if __name__ == "__main__": main()
