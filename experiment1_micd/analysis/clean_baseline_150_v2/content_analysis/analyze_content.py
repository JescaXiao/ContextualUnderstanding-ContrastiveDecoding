#!/usr/bin/env python3
"""Offline content analysis for the shared-prompt 150-example run.

This script reads existing results and traces only. It does not load a model
or modify any experiment output.
"""

import csv
import json
import re
from collections import Counter
from pathlib import Path

import numpy as np
from transformers import AutoTokenizer


PROJECT_ROOT = Path(__file__).resolve().parents[3]
RUN_DIR = PROJECT_ROOT / "outputs/clean_baseline_150_v2_20260927"
OUT_DIR = PROJECT_ROOT / "analysis/clean_baseline_150_v2/content_analysis"
MODEL_DIR = Path("/mnt/data/xiaowenxi/models/Qwen3-8B")


# These labels are qualitative descriptions of the question, gold answer, and
# observed Open-book/MICD outputs. They are not new correctness labels.
CONTENT_LABELS = {
    "-2049551589682654986": {
        "question_type": "time-sensitive version/date",
        "pattern": "context-time conflict",
        "description": "Open follows the 2018 context; MICD substitutes a newer model-knowledge date/version.",
    },
    "-6017873780996025911": {
        "question_type": "definition",
        "pattern": "overqualification",
        "description": "Both begin with the definition; MICD adds a caveat that the exact number depends on a dataset/model.",
    },
    "837987629649092236": {
        "question_type": "historical date",
        "pattern": "date substitution",
        "description": "Open gives the gold 2016 date; MICD selects a different 2015 date.",
    },
    "7522947951683718709": {
        "question_type": "opening date/year",
        "pattern": "redundant qualification",
        "description": "Both mention 2020; MICD adds a delayed-opening narrative, and the judge marks the longer wording wrong.",
    },
    "-2552145293528378476": {
        "question_type": "diet/fact list",
        "pattern": "unsupported extra detail",
        "description": "MICD preserves the plant-food answer but appends an additional dung-fungus detail.",
    },
    "8445480979399089918": {
        "question_type": "origin/source",
        "pattern": "long-answer continuation",
        "description": "Both produce long explanatory continuations; the paths diverge late and are vulnerable to length/continuation effects.",
    },
    "-4846330438469216667": {
        "question_type": "entity/list",
        "pattern": "boilerplate-to-answer rescue",
        "description": "Open stops at a preamble; MICD emits a concrete station name, although the gold aliases contain two stations.",
    },
    "-6140048837740392599": {
        "question_type": "historical time range",
        "pattern": "range refinement",
        "description": "MICD changes a broad early/mid-19th-century range to a narrower early-1820s/1830s range.",
    },
    "1735766792677422630": {
        "question_type": "cast/attribution",
        "pattern": "concise paraphrase",
        "description": "MICD keeps the cast attribution while removing the longer recording-process explanation.",
    },
    "1321443496772706078": {
        "question_type": "historical date",
        "pattern": "non-answer-to-direct-answer rescue",
        "description": "Open says the context does not mention the date; MICD provides the post-World-War-I answer.",
    },
    "-8153368396899020971": {
        "question_type": "date with semantic ambiguity",
        "pattern": "made-versus-released disambiguation",
        "description": "Open gives filming dates; MICD includes the release date matching the gold alias, while also mentioning filming.",
    },
    "1191475065742248285": {
        "question_type": "quantity/market-share distinction",
        "pattern": "qualification and disambiguation",
        "description": "MICD states the 33% rough-diamond market share and explicitly distinguishes it from ownership of all world diamonds.",
    },
    "741276805202122163": {
        "question_type": "named entity/list",
        "pattern": "list compression",
        "description": "Open lists several names; MICD selects Alexandre Desplat, the gold person alias.",
    },
    "8761534532663338953": {
        "question_type": "role/definition",
        "pattern": "focused paraphrase",
        "description": "MICD compresses the role into duties and includes investigation/research-related content.",
    },
}


def load_records():
    with (RUN_DIR / "results.jsonl").open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle]


def load_array(record, key):
    trace_file = Path(record["methods"]["micd"]["trace_file"])
    path = trace_file if trace_file.is_absolute() else PROJECT_ROOT / trace_file
    with np.load(path, allow_pickle=False) as data:
        return data[key].astype(np.float64)


def first_divergence(open_ids, micd_ids):
    for step, (open_id, micd_id) in enumerate(zip(open_ids, micd_ids)):
        if open_id != micd_id:
            return step, "token"
    if len(open_ids) != len(micd_ids):
        return min(len(open_ids), len(micd_ids)), "length"
    return None, "none"


def compact(text, limit=480):
    text = re.sub(r"\s+", " ", str(text)).strip()
    return text if len(text) <= limit else text[: limit - 3] + "..."


def norm_text(text):
    return re.sub(r"\s+", " ", str(text)).strip()


def content_norm(text):
    """Normalize case/punctuation for a descriptive core-containment check."""
    return re.sub(r"[^a-z0-9]+", " ", str(text).lower()).strip()


def verdict(record, method):
    return record["methods"][method].get("judge", {}).get("correct") is True


def token_text(tokenizer, token_id):
    return str(tokenizer.convert_ids_to_tokens(int(token_id))).replace("\n", "\\n")


def stable_softmax(values):
    shifted = values - np.max(values)
    probabilities = np.exp(shifted)
    return probabilities / probabilities.sum()


def rank(values, token_id):
    return int(1 + np.sum(values > values[int(token_id)]))


def divergence_row(record, tokenizer):
    open_method = record["methods"]["open_book"]
    micd_method = record["methods"]["micd"]
    step, kind = first_divergence(open_method["generated_ids"], micd_method["generated_ids"])
    row = {
        "example_id": record["example_id"],
        "question": record["question"],
        "first_divergence_step": step,
        "first_divergence_kind": kind,
        "open_answer": open_method["answer"],
        "micd_answer": micd_method["answer"],
        "open_length": len(open_method["generated_ids"]),
        "micd_length": len(micd_method["generated_ids"]),
        "open_termination": open_method.get("termination_reason"),
        "micd_termination": micd_method.get("termination_reason"),
    }
    if step is None or kind != "token":
        return row

    arrays = {key: load_array(record, key)[step] for key in ("z0", "zp", "zm")}
    arrays["micd"] = arrays["z0"] + arrays["zp"] - arrays["zm"]
    open_id = int(open_method["generated_ids"][step])
    micd_id = int(micd_method["generated_ids"][step])
    probabilities = {key: stable_softmax(values) for key, values in arrays.items()}
    for name, values in arrays.items():
        row[f"{name}_open_score"] = float(values[open_id])
        row[f"{name}_micd_score"] = float(values[micd_id])
        row[f"{name}_micd_minus_open"] = float(values[micd_id] - values[open_id])
        row[f"{name}_open_rank"] = rank(values, open_id)
        row[f"{name}_micd_rank"] = rank(values, micd_id)
        row[f"{name}_open_probability"] = float(probabilities[name][open_id])
        row[f"{name}_micd_probability"] = float(probabilities[name][micd_id])
    row.update({
        "open_token_id": open_id,
        "open_token": token_text(tokenizer, open_id),
        "micd_token_id": micd_id,
        "micd_token": token_text(tokenizer, micd_id),
        "zplus_minus_zminus_micd_minus_open": float(
            arrays["zp"][micd_id] - arrays["zm"][micd_id]
            - arrays["zp"][open_id] + arrays["zm"][open_id]
        ),
    })
    return row


def content_rows(records, tokenizer):
    rows = []
    for record in records:
        eid = str(record["example_id"])
        if eid not in CONTENT_LABELS:
            continue
        label = CONTENT_LABELS[eid]
        open_correct = verdict(record, "open_book")
        micd_correct = verdict(record, "micd")
        category = "B" if open_correct and not micd_correct else "C" if not open_correct and micd_correct else "other"
        divergence = divergence_row(record, tokenizer)
        rows.append({
            "category": category,
            "example_id": eid,
            "question": record["question"],
            "gold_answers": json.dumps(record["gold_answers"], ensure_ascii=False),
            "open_answer": record["methods"]["open_book"]["answer"],
            "micd_answer": record["methods"]["micd"]["answer"],
            "cad_answer": record["methods"]["cad"]["answer"],
            "question_type": label["question_type"],
            "content_pattern": label["pattern"],
            "content_observation": label["description"],
            "first_divergence_step": divergence.get("first_divergence_step"),
            "open_length": divergence.get("open_length"),
            "micd_length": divergence.get("micd_length"),
            "open_termination": divergence.get("open_termination"),
            "micd_termination": divergence.get("micd_termination"),
            "negative_example_id": record.get("negative_example_id"),
            "c_plus": compact(record.get("c_plus", ""), 900),
            "c_minus": compact(record.get("c_minus", ""), 900),
        })
    return rows


def extension_rows(records, tokenizer):
    rows = []
    for record in records:
        raw_open_answer = norm_text(record["methods"]["open_book"]["answer"])
        raw_micd_answer = norm_text(record["methods"]["micd"]["answer"])
        open_answer = content_norm(raw_open_answer)
        micd_answer = content_norm(raw_micd_answer)
        raw_prefix = len(raw_micd_answer) > len(raw_open_answer) and raw_micd_answer.startswith(raw_open_answer)
        core_containment = len(micd_answer) > len(open_answer) and open_answer in micd_answer
        if not (raw_prefix or core_containment):
            continue
        if raw_prefix:
            relation = "raw_whitespace_prefix"
            extension_text = raw_micd_answer[len(raw_open_answer):].strip()
        elif micd_answer.startswith(open_answer):
            relation = "normalized_prefix"
            extension_text = micd_answer[len(open_answer):].strip()
        else:
            relation = "core_contained_not_prefix"
            extension_text = micd_answer.replace(open_answer, "", 1).strip()
        row = divergence_row(record, tokenizer)
        row.update({
            "judge_open": verdict(record, "open_book"),
            "judge_micd": verdict(record, "micd"),
            "question": record["question"],
            "gold_answers": json.dumps(record["gold_answers"], ensure_ascii=False),
            "open_answer": record["methods"]["open_book"]["answer"],
            "micd_answer": record["methods"]["micd"]["answer"],
            "raw_open_answer": raw_open_answer,
            "raw_micd_answer": raw_micd_answer,
            "extension_relation": relation,
            "raw_prefix": raw_prefix,
            "core_containment": core_containment,
            "extension_text": extension_text,
            "open_eos": record["methods"]["open_book"].get("eos_terminated"),
            "micd_eos": record["methods"]["micd"].get("eos_terminated"),
            "open_truncated": record["methods"]["open_book"].get("length_truncated"),
            "micd_truncated": record["methods"]["micd"].get("length_truncated"),
        })
        rows.append(row)
    return rows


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


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def build_report(records, content, extensions):
    counts = Counter()
    for record in records:
        counts[(verdict(record, "open_book"), verdict(record, "micd"))] += 1

    strict_extensions = [row for row in extensions if row["raw_prefix"] is True]
    def mean_field(field):
        values = [float(row[field]) for row in strict_extensions]
        return float(np.mean(values)) if values else None

    strict_summary = {
        "n": len(strict_extensions),
        "zplus_mean": mean_field("zp_micd_minus_open"),
        "zminus_mean": mean_field("zm_micd_minus_open"),
        "micd_mean": mean_field("micd_micd_minus_open"),
        "zplus_negative": sum(float(row["zp_micd_minus_open"]) < 0 for row in strict_extensions),
        "zminus_negative": sum(float(row["zm_micd_minus_open"]) < 0 for row in strict_extensions),
        "micd_positive": sum(float(row["micd_micd_minus_open"]) > 0 for row in strict_extensions),
        "micd_zero": sum(float(row["micd_micd_minus_open"]) == 0 for row in strict_extensions),
    }

    method_lines = []
    for method in ("closed_book", "open_book", "cad", "micd"):
        methods = [record["methods"][method] for record in records]
        method_lines.append(
            f"| {method} | 150 | {sum(x['exact_match'] for x in methods)} | "
            f"{sum(x.get('judge', {}).get('correct') is True for x in methods)} | "
            f"{sum(x.get('eos_terminated') is True for x in methods)} | "
            f"{sum(x.get('length_truncated') is True for x in methods)} |"
        )

    content_lines = [
        "# Content Analysis: Clean Baseline v2",
        "",
        "This is an offline analysis of the existing 150-example run. The operational primary label here is the saved LLM judge label; no model inference was run.",
        "The judge is the same Qwen3-8B checkpoint used for generation, so it is not an independent evaluator.",
        "",
        "## Overall results",
        "",
        "| Method | N | EM correct | Judge correct | EOS | Length truncated |",
        "|---|---:|---:|---:|---:|---:|",
        *method_lines,
        "",
        "## Open-book to MICD paired outcomes under judge",
        "",
        f"A (both correct): {counts[(True, True)]}; B (Open correct, MICD wrong): {counts[(True, False)]}; C (Open wrong, MICD correct): {counts[(False, True)]}; D (both wrong): {counts[(False, False)]}.",
        "",
        "## Content-level B/C table",
        "",
        "The labels below describe observed question/answer behavior. They are not claims about the hidden cause of the logits.",
        "",
        "| Group | Example | Question | Question type | Content pattern | Observed result |",
        "|---|---|---|---|---|---|",
    ]
    for row in sorted(content, key=lambda x: (x["category"], x["example_id"])):
        content_lines.append(
            f"| {row['category']} | `{row['example_id']}` | {compact(row['question'], 100)} | {row['question_type']} | {row['content_pattern']} | {row['content_observation']} |"
        )

    content_lines += [
        "",
        "## What the B/C cases suggest",
        "",
        "B cases are heterogeneous. Two are factual/date conflicts, one is an unsupported extra detail, one is an overqualified definition, one is a redundancy/answer-granularity case, and one is a long continuation where the answer is vulnerable to generation-length effects. Thus 'MICD harm' is not one content pattern in this sample.",
        "",
        "C cases are also heterogeneous. They include refusal/boilerplate-to-answer rescues, temporal interpretation or precision changes, concise paraphrase rescues, and disambiguation of a quantity or named-entity answer. The common surface feature is that MICD changes the answer form or focus, but the content reason differs by question.",
        "",
        "## MICD answer extensions",
        "",
        f"Using the saved answer strings, {sum(r['raw_prefix'] is True for r in extensions)} of 150 MICD answers are strict whitespace-normalized prefix extensions of Open-book answers. Under case/punctuation-normalized core containment, {sum(r['core_containment'] is True for r in extensions)} cases retain the Open-book answer while adding or wrapping content. These are descriptive answer-text observations, not assertions that the Open-book answer was complete or correct.",
        "",
        "| Quantity | Count |",
        "|---|---:|",
        f"| Strict whitespace-normalized prefix extension | {sum(r['raw_prefix'] is True for r in extensions)} |",
        f"| Case/punctuation-normalized prefix extension | {sum(r['extension_relation'] in {'raw_whitespace_prefix', 'normalized_prefix'} for r in extensions)} |",
        f"| Core contained but not a prefix | {sum(r['extension_relation'] == 'core_contained_not_prefix' for r in extensions)} |",
        f"| All extension candidates including punctuation-only cases | {len(extensions)} |",
        f"| Extension cases where Open is judge-correct | {sum(row['judge_open'] for row in extensions)} |",
        f"| Extension cases where MICD is judge-correct | {sum(row['judge_micd'] for row in extensions)} |",
        f"| Open EOS and MICD not EOS | {sum(row['open_eos'] is True and row['micd_eos'] is not True for row in extensions)} |",
        f"| Both EOS | {sum(row['open_eos'] is True and row['micd_eos'] is True for row in extensions)} |",
        f"| MICD length-truncated | {sum(row['micd_truncated'] is True for row in extensions)} |",
        "",
        "The full extension rows, including the first divergence step and saved-logit margins, are in `micd_extension_cases.csv`.",
        "",
        "For the 10 strict prefix cases, the first divergence was Open-book EOS versus a non-EOS MICD token in all cases. At that step, the MICD-token minus Open-token margin in z+ was negative in {zplus_negative}/{n} cases (mean {zplus_mean:+.4f}); the same margin in z- was negative in {zminus_negative}/{n} cases (mean {zminus_mean:+.4f}); the final MICD margin was positive in {micd_positive}/{n} and tied in {micd_zero}/{n} (mean {micd_mean:+.4f}). Both trajectories eventually ended in EOS for all 10 strict cases, and none of these MICD outputs hit the length cap.".format(**strict_summary),
        "",
        "## Interpreting the additions",
        "",
        "1. The prompt asks for a concise final answer, but it also says to include all necessary information. For definition, list, date, and attribution questions, the model can interpret a complete explanatory clause as part of the final answer. The instruction therefore reduces reasoning-style output but does not impose a hard one-span answer format.",
        "2. MICD does not append text through a separate post-processing step. At the first divergence, it selects a different token using the combined score `z_MICD = z0 + z+ - z-`; later tokens are generated autoregressively from that new prefix. A small early change can therefore lead to a longer explanatory continuation.",
        "3. In the strict prefix cases, the Open-book path selects EOS while MICD selects a non-EOS continuation. The relevant quantity is the final score margin between those two tokens: `[z0(m)-z0(e)] + [z+(m)-z+(e)] - [z-(m)-z-(e)]`. A positive value means the continuation token beats EOS under MICD at that step. It does not mean that z+ alone preferred the continuation.",
        "4. The observed extensions include both helpful and harmful cases, and some occur with both paths eventually ending in EOS. Therefore the phenomenon is not reducible to EOS truncation alone; it is partly a consequence of the token-level stopping/continuation decision and partly the model's interpretation of what counts as a concise complete answer.",
        "",
        "## Limits",
        "",
        "The judge is not independent, the B/C sample counts are small, and the qualitative content labels are descriptive. The current data do not establish that a specific content feature causes MICD to rescue or harm an answer. A separate human or independent judge evaluation would be needed to distinguish true semantic changes from evaluator sensitivity to answer format.",
        "",
    ]
    return "\n".join(content_lines)


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    records = load_records()
    if len(records) != 150:
        raise ValueError(f"Expected 150 records, found {len(records)}")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR, local_files_only=True)
    content = content_rows(records, tokenizer)
    if len(content) != 14:
        raise ValueError(f"Expected 14 manually classified judge B/C cases, found {len(content)}")
    extensions = extension_rows(records, tokenizer)
    write_csv(OUT_DIR / "judge_content_cases.csv", content)
    write_csv(OUT_DIR / "micd_extension_cases.csv", extensions)
    write_json(OUT_DIR / "extension_summary.json", {
        "run": str(RUN_DIR),
        "records": len(records),
        "extension_candidates_including_punctuation_only": len(extensions),
        "raw_whitespace_prefix_extensions": sum(row["raw_prefix"] is True for row in extensions),
        "core_containment_extensions": sum(row["core_containment"] is True for row in extensions),
        "normalized_prefix_extensions": sum(row["extension_relation"] in {"raw_whitespace_prefix", "normalized_prefix"} for row in extensions),
        "core_contained_not_prefix": sum(row["extension_relation"] == "core_contained_not_prefix" for row in extensions),
        "open_correct_extensions": sum(row["judge_open"] for row in extensions),
        "micd_correct_extensions": sum(row["judge_micd"] for row in extensions),
        "open_eos_micd_non_eos": sum(row["open_eos"] is True and row["micd_eos"] is not True for row in extensions),
        "both_eos": sum(row["open_eos"] is True and row["micd_eos"] is True for row in extensions),
        "micd_length_truncated": sum(row["micd_truncated"] is True for row in extensions),
    })
    (OUT_DIR / "content_analysis_report.md").write_text(
        build_report(records, content, extensions), encoding="utf-8"
    )
    print(json.dumps({
        "records": len(records),
        "judge_content_cases": len(content),
        "extensions": len(extensions),
        "out_dir": str(OUT_DIR),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
