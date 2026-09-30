#!/usr/bin/env python3
"""Generate detailed offline B/C token-distribution reports for clean baseline v2."""

import csv
import json
import re
from collections import Counter
from pathlib import Path

import numpy as np
from transformers import AutoTokenizer


ROOT = Path(__file__).resolve().parents[2]
RUN_DIR = ROOT / "outputs/clean_baseline_150_v2_20260927"
OUT_DIR = ROOT / "analysis/clean_baseline_150_v2/full_bc"
MODEL_DIR = Path("/mnt/data/xiaowenxi/models/Qwen3-8B")
TOP_K = 10


def load_records():
    with (RUN_DIR / "results.jsonl").open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle]


def load_arrays(record):
    trace_file = Path(record["methods"]["micd"]["trace_file"])
    path = trace_file if trace_file.is_absolute() else ROOT / trace_file
    with np.load(path, allow_pickle=False) as data:
        return {key: data[key].astype(np.float64) for key in data.files}


def first_divergence(open_ids, micd_ids):
    for step, (open_id, micd_id) in enumerate(zip(open_ids, micd_ids)):
        if open_id != micd_id:
            return step, "token"
    if len(open_ids) != len(micd_ids):
        return min(len(open_ids), len(micd_ids)), "length"
    return None, "none"


def normalize_token(token):
    return str(token).replace("\n", "\\n").replace("|", "\\|")


def compact(text, limit=900):
    text = re.sub(r"\s+", " ", str(text)).strip()
    return text if len(text) <= limit else text[: limit - 3] + "..."


def softmax(values):
    shifted = values - np.max(values)
    exp_values = np.exp(shifted)
    return exp_values / exp_values.sum()


def rank(values, token_id):
    return int(1 + np.sum(values > values[int(token_id)]))


def top_items(values, tokenizer, labels, k=TOP_K):
    probabilities = softmax(values)
    ids = np.argsort(values)[-k:][::-1]
    items = []
    for position, token_id in enumerate(ids, 1):
        token_id = int(token_id)
        items.append({
            "rank": position,
            "token_id": token_id,
            "token": str(tokenizer.convert_ids_to_tokens(token_id)),
            "score": float(values[token_id]),
            "probability": float(probabilities[token_id]),
            "label": ",".join(labels.get(token_id, [])),
        })
    return items, probabilities


def verdict(record, metric, method):
    if metric == "em":
        return record["methods"][method]["exact_match"] is True
    return record["methods"][method].get("judge", {}).get("correct") is True


def case_groups(records, metric):
    groups = {"B": [], "C": []}
    for record in records:
        open_correct = verdict(record, metric, "open_book")
        micd_correct = verdict(record, metric, "micd")
        if open_correct and not micd_correct:
            groups["B"].append(record)
        elif not open_correct and micd_correct:
            groups["C"].append(record)
    return groups


def build_case(record, metric, category, tokenizer):
    open_trace = record["methods"]["open_book"]
    micd_trace = record["methods"]["micd"]
    step, kind = first_divergence(open_trace["generated_ids"], micd_trace["generated_ids"])
    case = {
        "metric": metric,
        "category": category,
        "record": record,
        "step": step,
        "kind": kind,
        "open_id": None,
        "micd_id": None,
        "gold_id": None,
        "topk": {},
        "candidate_rows": [],
        "margins": {},
    }
    if step is None or kind != "token":
        return case

    arrays = load_arrays(record)
    z0 = arrays["z0"][step]
    zp = arrays["zp"][step]
    zm = arrays["zm"][step]
    delta = zp - zm
    micd = z0 + delta
    distributions = {"z0": z0, "z+": zp, "z-": zm, "z+-z-": delta, "MICD": micd}

    open_id = int(open_trace["generated_ids"][step])
    micd_id = int(micd_trace["generated_ids"][step])
    gold_ids = tokenizer(record["gold_answers"][0], add_special_tokens=False)["input_ids"] if record["gold_answers"] else []
    gold_id = int(gold_ids[step]) if step < len(gold_ids) else None
    labels = {open_id: ["OPEN"], micd_id: ["MICD"]}
    if gold_id is not None:
        labels.setdefault(gold_id, []).append("GOLD_CANONICAL")

    topk = {}
    probabilities = {}
    for name, values in distributions.items():
        items, probs = top_items(values, tokenizer, labels)
        topk[name] = items
        probabilities[name] = probs

    candidate_ids = [open_id, micd_id]
    if gold_id is not None and gold_id not in candidate_ids:
        candidate_ids.append(gold_id)
    candidate_rows = []
    for token_id in candidate_ids:
        token_id = int(token_id)
        row = {
            "token_id": token_id,
            "token": str(tokenizer.convert_ids_to_tokens(token_id)),
            "role": "OPEN" if token_id == open_id else ("MICD" if token_id == micd_id else "GOLD_CANONICAL"),
        }
        for name, values in distributions.items():
            row[f"{name}_score"] = float(values[token_id])
            row[f"{name}_probability"] = float(probabilities[name][token_id])
            row[f"{name}_rank"] = rank(values, token_id)
        candidate_rows.append(row)

    margins = {
        "z0_m_minus_o": float(z0[micd_id] - z0[open_id]),
        "zp_m_minus_o": float(zp[micd_id] - zp[open_id]),
        "zm_m_minus_o": float(zm[micd_id] - zm[open_id]),
        "delta_m_minus_o": float(delta[micd_id] - delta[open_id]),
        "micd_m_minus_o": float(micd[micd_id] - micd[open_id]),
    }
    case.update({
        "open_id": open_id,
        "micd_id": micd_id,
        "gold_id": gold_id,
        "topk": topk,
        "candidate_rows": candidate_rows,
        "margins": margins,
    })
    return case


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


def case_title(case):
    return f"{case['metric'].upper()} {case['category']} | {case['record']['example_id']}"


def support_sentence(case):
    m = case["margins"]
    delta = m["delta_m_minus_o"]
    if m["zp_m_minus_o"] < 0:
        zplus_text = "z+ favors Open's token"
    elif m["zp_m_minus_o"] > 0:
        zplus_text = "z+ favors MICD's token"
    else:
        zplus_text = "z+ is tied"
    if m["zm_m_minus_o"] < 0:
        zminus_text = "z- raw logits favor Open's token; subtracting z- gives MICD's token a relative advantage"
    elif m["zm_m_minus_o"] > 0:
        zminus_text = "z- raw logits favor MICD's token; subtracting z- gives Open's token a relative advantage"
    else:
        zminus_text = "z- is tied"
    return (
        f"At this step, {zplus_text}; {zminus_text}. "
        f"The contrastive margin for MICD's token is {delta:+.4f}, and the final MICD margin is "
        f"{m['micd_m_minus_o']:+.4f}."
    )


def format_topk(items):
    cells = []
    for item in items:
        label = f" [{item['label']}]" if item["label"] else ""
        cells.append(
            f"{item['rank']}. `{normalize_token(item['token'])}` (id={item['token_id']}){label}; "
            f"score={item['score']:.4f}; p={item['probability']:.6g}"
        )
    return "<br>".join(cells)


def render_case(case):
    record = case["record"]
    methods = record["methods"]
    lines = [
        f"## {case_title(case)}",
        "",
        f"- Question: {record['question']}",
        f"- Example ID: `{record['example_id']}`; source index: `{record['source_example_index']}`",
        f"- Gold aliases: `{json.dumps(record['gold_answers'], ensure_ascii=False)}`",
        f"- Open-book answer: `{methods['open_book']['answer']}`",
        f"- MICD answer: `{methods['micd']['answer']}`",
        f"- CAD answer: `{methods['cad']['answer']}`",
        f"- Closed-book answer: `{methods['closed_book']['answer']}`",
        f"- Open correct under this standard: `{verdict(record, case['metric'], 'open_book')}`; MICD correct: `{verdict(record, case['metric'], 'micd')}`",
        f"- Negative example ID: `{record.get('negative_example_id')}`; negative question: {record.get('c_minus_question')}",
        f"- c+ snippet: {compact(record.get('c_plus', ''))}",
        f"- c- snippet: {compact(record.get('c_minus', ''))}",
        f"- Open length/termination: `{len(methods['open_book']['generated_ids'])}` / `{methods['open_book'].get('termination_reason')}`",
        f"- MICD length/termination: `{len(methods['micd']['generated_ids'])}` / `{methods['micd'].get('termination_reason')}`",
        f"- First Open/MICD divergence: step `{case['step']}` (`{case['kind']}`)",
    ]
    if case["kind"] != "token":
        lines += ["", "No token-level distribution is available at a token divergence for this case.", ""]
        return lines

    open_token = next(row for row in case["candidate_rows"] if row["role"] == "OPEN")
    micd_token = next(row for row in case["candidate_rows"] if row["role"] == "MICD")
    gold_rows = [row for row in case["candidate_rows"] if row["role"] == "GOLD_CANONICAL"]
    gold_text = f"`{normalize_token(gold_rows[0]['token'])}` (id={gold_rows[0]['token_id']})" if gold_rows else "unavailable at this free-running step"
    lines += [
        "",
        f"- Open-book selected token: `{normalize_token(open_token['token'])}` (id={open_token['token_id']})",
        f"- MICD selected token: `{normalize_token(micd_token['token'])}` (id={micd_token['token_id']})",
        f"- Canonical gold token at this free-running step: {gold_text}",
        "",
        "### Selected-token scores and probabilities",
        "",
        "Probabilities are softmax over the complete vocabulary. Scores are raw logits, except `MICD` which is the combined score `z0 + z+ - z-`.",
        "",
        "| Candidate | z0 score / p / rank | z+ score / p / rank | z- score / p / rank | z+-z- score / p / rank | MICD score / p / rank |",
        "|---|---|---|---|---|---|",
    ]
    for row in case["candidate_rows"]:
        lines.append(
            f"| {row['role']}: `{normalize_token(row['token'])}` (id={row['token_id']}) | "
            f"{row['z0_score']:.4f} / {row['z0_probability']:.6g} / {row['z0_rank']} | "
            f"{row['z+_score']:.4f} / {row['z+_probability']:.6g} / {row['z+_rank']} | "
            f"{row['z-_score']:.4f} / {row['z-_probability']:.6g} / {row['z-_rank']} | "
            f"{row['z+-z-_score']:.4f} / {row['z+-z-_probability']:.6g} / {row['z+-z-_rank']} | "
            f"{row['MICD_score']:.4f} / {row['MICD_probability']:.6g} / {row['MICD_rank']} |"
        )
    lines += [
        "",
        "### First-divergence top-k distributions",
        "",
        "Each row shows the top-10 tokens of the complete-vocabulary distribution at this step. `[OPEN]` and `[MICD]` mark the two selected candidates when they occur in top-10.",
        "",
        "| Distribution | Top-k tokens (token, id, raw score, full-vocabulary probability) |",
        "|---|---|",
    ]
    for name in ("z0", "z+", "z-", "z+-z-", "MICD"):
        lines.append(f"| `{name}` | {format_topk(case['topk'][name])} |")
    m = case["margins"]
    lines += [
        "",
        "### Margin interpretation",
        "",
        f"- `z0(m)-z0(o)` = `{m['z0_m_minus_o']:+.4f}`",
        f"- `z+(m)-z+(o)` = `{m['zp_m_minus_o']:+.4f}`",
        f"- `z-(m)-z-(o)` = `{m['zm_m_minus_o']:+.4f}`",
        f"- `(z+-z-)(m)-(z+-z-)(o)` = `{m['delta_m_minus_o']:+.4f}`",
        f"- `MICD(m)-MICD(o)` = `{m['micd_m_minus_o']:+.4f}`",
        f"- {support_sentence(case)}",
        "",
        "The gold-token row is only a canonical-alias token at the free-running step; it is not a teacher-forced answer probability.",
        "",
        "---",
        "",
    ]
    return lines


def pattern_row(case):
    record = case["record"]
    m = case["margins"]
    eos_id = 151645
    open_id = case.get("open_id")
    micd_id = case.get("micd_id")
    if case["kind"] != "token":
        stop_pattern = "length_or_no_token_divergence"
    elif open_id == eos_id and micd_id != eos_id:
        stop_pattern = "open_stops_micd_continues"
    elif open_id != eos_id and micd_id == eos_id:
        stop_pattern = "open_continues_micd_stops"
    else:
        stop_pattern = "content_to_content"
    return {
        "metric": case["metric"],
        "category": case["category"],
        "example_id": record["example_id"],
        "step": case["step"],
        "stop_pattern": stop_pattern,
        "z0_m_minus_o": m.get("z0_m_minus_o"),
        "zp_m_minus_o": m.get("zp_m_minus_o"),
        "zm_m_minus_o": m.get("zm_m_minus_o"),
        "delta_m_minus_o": m.get("delta_m_minus_o"),
        "micd_m_minus_o": m.get("micd_m_minus_o"),
        "zplus_favors_open": m.get("zp_m_minus_o", 0) < 0,
        "zminus_favors_open": m.get("zm_m_minus_o", 0) < 0,
        "contrastive_advantage_for_micd": m.get("delta_m_minus_o", 0) > 0,
        "base_favors_micd": m.get("z0_m_minus_o", 0) > 0,
    }


def pattern_summary(rows):
    output = []
    for metric in ("em", "judge"):
        for category in ("B", "C"):
            selected = [row for row in rows if row["metric"] == metric and row["category"] == category]
            n = len(selected)
            for pattern in ("open_stops_micd_continues", "open_continues_micd_stops", "content_to_content", "length_or_no_token_divergence"):
                count = sum(row["stop_pattern"] == pattern for row in selected)
                output.append({"metric": metric, "category": category, "pattern": pattern, "n": n, "count": count, "fraction": count / n if n else None})
            for field in ("zplus_favors_open", "zminus_favors_open", "contrastive_advantage_for_micd", "base_favors_micd"):
                count = sum(bool(row[field]) for row in selected)
                output.append({"metric": metric, "category": category, "pattern": field, "n": n, "count": count, "fraction": count / n if n else None})
    return output


def write_pattern_report(path, pattern_rows, summaries):
    lines = [
        "# Rescue/Harm Pattern Summary",
        "",
        "This is a descriptive grouping of the first-divergence traces. It is not a causal explanation.",
        "",
        "## Definitions",
        "",
        "- `z+ favors Open`: `z+(m)-z+(o) < 0`.",
        "- `z- favors Open`: `z-(m)-z-(o) < 0`; because MICD subtracts z-, this can create a relative advantage for m.",
        "- `contrastive advantage for MICD`: `(z+-z-)(m)-(z+-z-)(o) > 0`.",
        "- `open_stops_micd_continues`: Open selects EOS and MICD selects a non-EOS token at the first divergence.",
        "- `content_to_content`: both selected tokens are non-EOS at the first divergence.",
        "",
        "## Counts",
        "",
        "| Evaluation | Group | N | Open stops / MICD continues | Content-to-content | z+ favors Open | z- favors Open | Contrastive advantage for MICD |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for metric in ("em", "judge"):
        for category in ("B", "C"):
            selected = [row for row in summaries if row["metric"] == metric and row["category"] == category]
            values = {row["pattern"]: row["count"] for row in selected}
            n = next((row["n"] for row in selected), 0)
            lines.append(
                f"| {metric} | {category} | {n} | {values.get('open_stops_micd_continues', 0)} | "
                f"{values.get('content_to_content', 0)} | {values.get('zplus_favors_open', 0)} | "
                f"{values.get('zminus_favors_open', 0)} | {values.get('contrastive_advantage_for_micd', 0)} |"
            )
    lines += [
        "",
        "## Observed patterns",
        "",
        "1. **EOS/verbosity harm (primarily visible under EM).** In EM B, 6/11 cases have Open selecting EOS while MICD continues. These cases include answers that were already exact under Open-book but became explanatory or otherwise longer under MICD. This is a format-sensitive harm pattern, not necessarily a semantic knowledge failure.",
        "",
        "2. **Content-to-content substitution.** All LLM-judge B/C cases and both EM C cases diverge between two non-EOS content tokens. These require semantic inspection; EOS behavior alone cannot explain them.",
        "",
        "3. **Relevant-context preference is not sufficient to predict the final MICD token.** In every B/C group here, z+ gives the Open-selected token the larger raw-logit margin. MICD can still select m because the final score also subtracts z- and includes z0.",
        "",
        "4. **Negative-context differential is the direct contrastive lever.** z- favors the Open token in 11/13 EM B/C cases and 12/14 judge B/C cases. When this support is stronger than the corresponding z+ support, subtracting z- gives m a positive contrastive margin. This occurs in both rescue and harm cases, so it is not by itself a correctness predictor.",
        "",
        "5. **Rescue versus harm differs in the correctness of the promoted token, not necessarily in the direction of the arithmetic.** The same operation can promote a semantically useful continuation in C or an unnecessary/incorrect continuation in B. The current sample is too small to define a reliable classifier.",
        "",
        "## Caution",
        "",
        "The LLM judge is the same Qwen3-8B checkpoint used for generation and is not independent. The EM B group is strongly affected by exact short-answer formatting. These patterns should be validated with an independent judge or manual annotation and more samples.",
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    records = load_records()
    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR, local_files_only=True)
    cases = []
    for metric in ("em", "judge"):
        groups = case_groups(records, metric)
        for category in ("B", "C"):
            for record in groups[category]:
                cases.append(build_case(record, metric, category, tokenizer))

    token_rows = []
    candidate_rows = []
    pattern_rows = []
    markdown = [
        "# Complete B/C token-level analysis: clean baseline v2",
        "",
        "This report reads only the existing v2 results and full-logit NPZ traces. It does not run Qwen3-8B.",
        "",
        "`B` means Open-book correct -> MICD wrong; `C` means Open-book wrong -> MICD correct.",
        "The report is separated by evaluation standard: normalized EM and the saved same-Qwen LLM judge.",
        "",
        "Top-k probabilities are softmax probabilities over the complete vocabulary. Raw score margins are calculated directly from saved logits.",
        "",
    ]
    for metric, label in (("em", "Normalized EM"), ("judge", "LLM Judge")):
        markdown += [f"# {label}", ""]
        for category in ("B", "C"):
            selected = [case for case in cases if case["metric"] == metric and case["category"] == category]
            markdown += [f"## {category} cases ({len(selected)})", ""]
            if not selected:
                markdown += ["No cases under this evaluation standard.", ""]
            for case in selected:
                markdown.extend(render_case(case))
            for case in selected:
                pattern_rows.append(pattern_row(case))
                for name, items in case["topk"].items():
                    for item in items:
                        token_rows.append({
                            "metric": case["metric"], "category": case["category"],
                            "example_id": case["record"]["example_id"], "step": case["step"],
                            "distribution": name, **item,
                        })
                for row in case["candidate_rows"]:
                    candidate_rows.append({
                        "metric": case["metric"], "category": case["category"],
                        "example_id": case["record"]["example_id"], "step": case["step"],
                        **row,
                    })

    write_csv(OUT_DIR / "topk_distributions.csv", token_rows)
    write_csv(OUT_DIR / "candidate_scores.csv", candidate_rows)
    write_csv(OUT_DIR / "pattern_cases.csv", pattern_rows)
    summaries = pattern_summary(pattern_rows)
    write_csv(OUT_DIR / "pattern_summary.csv", summaries)
    write_pattern_report(OUT_DIR / "pattern_report.md", pattern_rows, summaries)
    (OUT_DIR / "complete_b_c_report.md").write_text("\n".join(markdown) + "\n", encoding="utf-8")

    pattern_json = {
        "source": str(RUN_DIR),
        "top_k": TOP_K,
        "eos_token_id": 151645,
        "case_counts": {
            f"{metric}_{category}": sum(case["metric"] == metric and case["category"] == category for case in cases)
            for metric in ("em", "judge") for category in ("B", "C")
        },
        "pattern_summary": summaries,
    }
    (OUT_DIR / "pattern_summary.json").write_text(json.dumps(pattern_json, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps({
        "output_dir": str(OUT_DIR),
        "case_counts": pattern_json["case_counts"],
        "topk_rows": len(token_rows),
        "candidate_rows": len(candidate_rows),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
