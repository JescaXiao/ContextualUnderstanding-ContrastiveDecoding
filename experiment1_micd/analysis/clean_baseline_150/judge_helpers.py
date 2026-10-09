#!/usr/bin/env python3
"""Independent Qwen3-14B judging and first-divergence record for clean-150.

This script reads the existing clean-150 answers and NPZ traces. It does not
run Qwen3-8B generation and never changes the source results. The independent
judge is applied only to the 14 B/C cases already identified by the frozen
same-Qwen audit.
"""

import argparse
import csv
import json
import re
import sys
from pathlib import Path

import numpy as np
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1]
ANALYSIS_DIR = SCRIPT_DIR
RUN_DIR = PROJECT_ROOT / "outputs" / "clean_baseline_150_v2_20260927"
RESULTS_PATH = RUN_DIR / "results.jsonl"

sys.path.insert(0, str(SCRIPT_DIR))
from first_divergence import contribution_row, group  # noqa: E402


METHODS = ("closed_book", "open_book", "cad", "micd")
METHOD_LABELS = {
    "closed_book": "Closed-book",
    "open_book": "Open-book",
    "cad": "CAD",
    "micd": "MICD",
}


def load_records():
    with RESULTS_PATH.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle]


def prompt_for_judge(question, gold_answers, candidate):
    aliases = "\n".join(f"- {answer}" for answer in gold_answers)
    return (
        "You are an independent evaluator for an open-domain Natural Questions "
        "answer. Judge the candidate answer semantically against the question "
        "and any accepted gold answer alias. A candidate may contain a short "
        "explanation or a complete sentence; it is CORRECT if it gives the "
        "right answer. Use REFUSAL only when the candidate explicitly refuses, "
        "says it cannot answer, or says the information is unavailable.\n\n"
        "Output exactly one label and nothing else: CORRECT, INCORRECT, or REFUSAL.\n\n"
        f"Question: {question}\n"
        f"Gold answer aliases:\n{aliases}\n"
        f"Candidate answer: {candidate}\n"
        "Label:"
    )


def parse_label(raw):
    upper = raw.strip().upper()
    match = re.search(r"\b(INCORRECT|CORRECT|REFUSAL)\b", upper)
    return match.group(1) if match else None


def model_device(model):
    return next(model.parameters()).device


@torch.inference_mode()
def judge_one(model, tokenizer, question, gold_answers, candidate):
    prompt = prompt_for_judge(question, gold_answers, candidate)
    messages = [{"role": "user", "content": prompt}]
    inputs = tokenizer.apply_chat_template(
        messages,
        tokenize=True,
        add_generation_prompt=True,
        enable_thinking=False,
        add_special_tokens=False,
        return_tensors="pt",
    )
    if isinstance(inputs, torch.Tensor):
        inputs = {"input_ids": inputs}
    if "attention_mask" not in inputs:
        inputs["attention_mask"] = torch.ones_like(inputs["input_ids"])
    device = model_device(model)
    inputs = {key: value.to(device) for key, value in inputs.items()}
    generated = model.generate(
        **inputs,
        do_sample=False,
        max_new_tokens=6,
        pad_token_id=tokenizer.eos_token_id,
    )
    prompt_length = inputs["input_ids"].shape[1]
    new_tokens = generated[0, prompt_length:]
    raw = tokenizer.decode(new_tokens, skip_special_tokens=True).strip()
    return {
        "label": parse_label(raw),
        "raw": raw,
        "status": "parsed" if parse_label(raw) else "unparsed",
    }


def resolve_trace(record):
    path = Path(record["methods"]["micd"]["trace_file"])
    return path if path.is_absolute() else PROJECT_ROOT / path


def decode_token(tokenizer, token_id):
    if token_id is None:
        return ""
    return tokenizer.decode([int(token_id)], skip_special_tokens=False).replace("\n", "\\n")


def first_divergence_token_values(record, row):
    if row["first_divergence_kind"] != "token":
        return None
    step = int(row["first_divergence_step"])
    open_id = int(row["open_token_id"])
    micd_id = int(row["micd_token_id"])
    with np.load(resolve_trace(record), allow_pickle=False) as trace:
        values = {}
        for name in ("open", "micd"):
            token_id = open_id if name == "open" else micd_id
            values[name] = {
                "token_id": token_id,
                "z0": float(trace["z0"][step, token_id]),
                "zp": float(trace["zp"][step, token_id]),
                "zm": float(trace["zm"][step, token_id]),
                "zp_minus_z0": float(trace["zp_minus_z0"][step, token_id]),
                "zp_minus_zm": float(trace["zp_minus_zm"][step, token_id]),
                "micd_score": float(trace["z0"][step, token_id] + trace["zp"][step, token_id] - trace["zm"][step, token_id]),
                "z0_minus_zm": float(trace["z0"][step, token_id] - trace["zm"][step, token_id]),
            }
        return values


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


def short(text, limit=900):
    text = str(text).replace("\r", " ").replace("\n", " ")
    return text if len(text) <= limit else text[:limit] + " ..."


def md_cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def write_readable_report(
    path,
    records,
    rows,
    judge_rows,
    generation_tokenizer,
    generation_tokenizer_path,
    selection_description="the frozen same-Qwen audit",
):
    bc_rows = [row for row in rows if row["judge_group"] in {"B", "C"}]
    by_id = {row["example_id"]: row for row in bc_rows}
    judge_by_id = {row["example_id"]: row for row in judge_rows}
    lines = [
        "# Clean-150 B/C cases: independent Qwen3-14B judgment",
        "",
        "This report reads the existing 150 generated records and their saved full-logit traces. It does not regenerate any answer and does not modify the original results.",
        "",
        "## Scope and fixed condition",
        "",
        f"- Source run: `{RUN_DIR}`",
        f"- Cases: `{len(records)}` B/C cases selected by {selection_description}",
        f"- Independent judge: `{judge_rows[0]['judge_model'] if judge_rows else 'unavailable'}`",
        f"- Generation tokenizer used only to decode token IDs: `{generation_tokenizer_path}`",
        "- Current clean-150 `c-` condition: the same fixed gold context from another NQ question is used for every sample.",
        "",
        "## First-divergence summary",
        "",
        "| Group | Cases | Step 0 | Later token step | Length-only/no token divergence |",
        "|---|---:|---:|---:|---:|",
    ]
    for label in ("B", "C"):
        selected = [r for r in rows if r["judge_group"] == label]
        lines.append(
            f"| {label} | {len(selected)} | "
            f"{sum(r['first_divergence_step'] == 0 for r in selected)} | "
            f"{sum(r['first_divergence_kind'] == 'token' and r['first_divergence_step'] > 0 for r in selected)} | "
            f"{sum(r['first_divergence_kind'] != 'token' for r in selected)} |"
        )
    lines += [
        "",
        "At alpha=1, for the first shared-prefix divergence from Open token `o` to MICD token `m`:",
        "",
        "```text",
        "MICD margin(m,o) = Open-book z+(m)-z+(o)",
        "                  + [z0(m)-z0(o)]",
        "                  - [z-(m)-z-(o)]",
        "```",
        "",
        "The report calls the two added terms `z0 contribution` and `-z- contribution`. Dominance is based on the larger absolute contribution; this is a descriptive decomposition, not a causal claim.",
        "",
        "## Case index",
        "",
        "| Group | Example ID | First divergence | Dominant added term | Question |",
        "|---|---|---:|---|---|",
    ]
    for row in bc_rows:
        lines.append(
            f"| {row['judge_group']} | `{row['example_id']}` | "
            f"{row['first_divergence_kind']}:{row['first_divergence_step']} | "
            f"{row.get('dominant_contribution', 'unavailable')} | {md_cell(short(row['question'], 180))} |"
        )

    lines += ["", "## Detailed cases", ""]
    for number, record in enumerate(records, start=1):
        row = by_id[record["example_id"]]
        judged = judge_by_id[record["example_id"]]
        lines += [
            f"### {number}. {row['judge_group']} — `{record['example_id']}`",
            "",
            f"**Question:** {record['question']}",
            "",
            f"**Gold answer aliases:** {', '.join(record['gold_answers'])}",
            "",
            f"**Negative example:** `{record['negative_example_id']}` — {record['c_minus_question']}",
            "",
            f"**Gold context ({len(record['gold_ctx'])} chars):** {short(record['gold_ctx'])}",
            "",
            f"**Negative context ({len(record['c_minus'])} chars):** {short(record['c_minus'])}",
            "",
            "#### Answers and independent judge",
            "",
            "| Method | Answer | Old same-Qwen judge | Qwen3-14B label | Raw judge output | Length | Termination |",
            "|---|---|---|---|---|---:|---|",
        ]
        for method in METHODS:
            result = record["methods"][method]
            new_judge = judged["methods"][method]
            final_label = new_judge.get("final_label", new_judge["label"])
            raw_label = new_judge.get("label")
            label_text = final_label if raw_label == final_label else f"{final_label} (raw: {raw_label})"
            lines.append(
                f"| {METHOD_LABELS[method]} | {md_cell(short(result['answer'], 400))} | "
                f"{result.get('judge', {}).get('correct')} | {label_text or 'UNPARSED'} | "
                f"{md_cell(new_judge['raw'])} | {result['generation_length']} | {result['termination_reason']} |"
            )
        lines += ["", "#### First divergence and score decomposition", ""]
        if row["first_divergence_kind"] != "token":
            lines += [
                f"No token-level divergence was recorded (`{row['first_divergence_kind']}` at step `{row['first_divergence_step']}`).",
                "",
            ]
            continue
        values = first_divergence_token_values(record, row)
        open_token = values["open"]["token_id"]
        micd_token = values["micd"]["token_id"]
        lines += [
            f"- First divergence step: `{row['first_divergence_step']}`",
            f"- Open-book selected token: `{open_token}` `{decode_token(generation_tokenizer, open_token)}`",
            f"- MICD selected token: `{micd_token}` `{decode_token(generation_tokenizer, micd_token)}`",
            f"- Open-book z+ margin (MICD token - Open token): `{row['open_margin_zplus_micd_minus_open']:.6g}`",
            f"- z0 contribution: `{row['z0_contribution_micd_minus_open']:.6g}`",
            f"- -z- contribution: `{row['minus_zminus_contribution_micd_minus_open']:.6g}`",
            f"- Final MICD margin: `{row['final_micd_margin_micd_minus_open']:.6g}`",
            f"- Absolute dominant contribution: `{row['dominant_contribution']}`",
            "",
            "| Token | ID | z0 | z+ | z- | z+ - z0 | z+ - z- | MICD z0+z+-z- | z0-z- |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
        ]
        for name, label in (("open", "Open-book"), ("micd", "MICD")):
            item = values[name]
            lines.append(
                f"| {label}: `{decode_token(generation_tokenizer, item['token_id'])}` | {item['token_id']} | "
                f"{item['z0']:.6g} | {item['zp']:.6g} | {item['zm']:.6g} | "
                f"{item['zp_minus_z0']:.6g} | {item['zp_minus_zm']:.6g} | "
                f"{item['micd_score']:.6g} | {item['z0_minus_zm']:.6g} |"
            )
        lines += [
            "",
            "The two-token comparison shows which added term changed the MICD margin at the first divergence. It does not by itself establish why the complete answer is semantically correct or incorrect.",
            "",
        ]
    path.write_text("\n".join(lines), encoding="utf-8")


def write_record(path, rows):
    all_rows = [r for r in rows if r["judge_group"] in {"B", "C"}]
    counts = {
        "all_records": 150,
        "bc_cases": len(all_rows),
        "bc_step0": sum(r["first_divergence_step"] == 0 for r in all_rows),
        "bc_later_token": sum(r["first_divergence_kind"] == "token" and r["first_divergence_step"] > 0 for r in all_rows),
        "bc_length_only_or_none": sum(r["first_divergence_kind"] != "token" for r in all_rows),
        "all_step0": sum(r["first_divergence_step"] == 0 for r in rows),
        "all_later_token": sum(r["first_divergence_kind"] == "token" and r["first_divergence_step"] > 0 for r in rows),
        "all_length_only_or_none": sum(r["first_divergence_kind"] != "token" for r in rows),
        "dominant_z0_bc": sum(r.get("dominant_contribution") == "z0" for r in all_rows),
        "dominant_minus_zminus_bc": sum(r.get("dominant_contribution") == "-z-" for r in all_rows),
        "dominant_tie_bc": sum(r.get("dominant_contribution") == "tie" for r in all_rows),
    }
    lines = [
        "# Phase 1 first-divergence experiment record",
        "",
        "This is a new offline record generated from the existing clean-150 run. No Qwen3-8B answers were regenerated and no source result was changed.",
        "",
        "## Frozen condition",
        "",
        "- Dataset: NQ; model generation: Qwen3-8B.",
        "- c+: current question's gold context.",
        "- c-: fixed across the clean-150 run, specifically the gold context for negative example `-5501481664893105662` (question: `who proposed that electrons behave like waves and particles`).",
        "- alpha: 1.0; MICD: `z0 + z+ - z-`.",
        "- Source: `outputs/clean_baseline_150_v2_20260927/results.jsonl` and its saved NPZ traces.",
        "",
        "## Where the first divergence falls",
        "",
        f"- All 150: step 0 = `{counts['all_step0']}` ({counts['all_step0']/150:.1%}); later token divergence = `{counts['all_later_token']}`; length-only/no token divergence = `{counts['all_length_only_or_none']}`.",
        f"- Frozen same-Qwen B/C cases (14): step 0 = `{counts['bc_step0']}` ({counts['bc_step0']/len(all_rows):.1%}); later token divergence = `{counts['bc_later_token']}`; length-only/no token divergence = `{counts['bc_length_only_or_none']}`.",
        "",
        "## alpha=1 contribution decomposition",
        "",
        "For Open-book token `o` and MICD token `m` at a shared-prefix first divergence:",
        "",
        "```text",
        "MICD margin(m,o) = [z+(m)-z+(o)]",
        "                  + [z0(m)-z0(o)]",
        "                  + [-z-(m)+z-(o)]",
        "```",
        "",
        f"Among the 14 B/C cases with token-level divergence, the larger absolute added term is z0 in `{counts['dominant_z0_bc']}`, -z- in `{counts['dominant_minus_zminus_bc']}`, and tied in `{counts['dominant_tie_bc']}`.",
        "",
        "A case list with step, selected tokens, raw scores, and the two contribution terms is in `first_divergence_contribution_14.csv`. The readable answer/context/judge report is in `b_c_readable_qwen14.md`.",
        "",
        "## Affected questions",
        "",
        "| Group | Example ID | Step | Dominant term | Question |",
        "|---|---|---:|---|---|",
    ]
    for r in all_rows:
        lines.append(f"| {r['judge_group']} | `{r['example_id']}` | {r['first_divergence_step']} | {r.get('dominant_contribution', 'unavailable')} | {md_cell(short(r['question'], 180))} |")
    path.write_text("\n".join(lines), encoding="utf-8")
    return counts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--judge-model", required=True)
    parser.add_argument("--generation-tokenizer", required=True)
    parser.add_argument("--output-dir", default=str(ANALYSIS_DIR))
    args = parser.parse_args()

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    records = load_records()
    if len(records) != 150:
        raise ValueError(f"Expected 150 records, found {len(records)}")
    contribution_rows = [contribution_row(record) for record in records]
    bc_pairs = [(record, row) for record, row in zip(records, contribution_rows) if row["judge_group"] in {"B", "C"}]
    if len(bc_pairs) != 14:
        raise ValueError(f"Expected the frozen audit to select 14 B/C cases, found {len(bc_pairs)}")

    print(f"Loading independent judge from {args.judge_model}", flush=True)
    tokenizer = AutoTokenizer.from_pretrained(args.judge_model, local_files_only=True)
    model = AutoModelForCausalLM.from_pretrained(
        args.judge_model,
        torch_dtype="auto",
        device_map="auto",
        local_files_only=True,
    )
    generation_tokenizer = AutoTokenizer.from_pretrained(args.generation_tokenizer, local_files_only=True)

    judge_rows = []
    for number, (record, row) in enumerate(bc_pairs, start=1):
        print(f"Judging case {number}/{len(bc_pairs)}: {record['example_id']}", flush=True)
        method_rows = {}
        for method in METHODS:
            result = judge_one(model, tokenizer, record["question"], record["gold_answers"], record["methods"][method]["answer"])
            method_rows[method] = {
                **result,
                "candidate": record["methods"][method]["answer"],
            }
        judge_rows.append({
            "example_id": record["example_id"],
            "index": record["index"],
            "judge_model": args.judge_model,
            "old_group": row["judge_group"],
            "methods": method_rows,
        })

    (out_dir / "qwen14_judge_bc.jsonl").write_text(
        "\n".join(json.dumps(row, ensure_ascii=False) for row in judge_rows) + "\n",
        encoding="utf-8",
    )
    token_rows = []
    for record, row in bc_pairs:
        item = {
            "example_id": row["example_id"],
            "index": row["index"],
            "judge_group": row["judge_group"],
            "question": row["question"],
            "first_divergence_step": row["first_divergence_step"],
            "first_divergence_kind": row["first_divergence_kind"],
            "open_length": row["open_length"],
            "micd_length": row["micd_length"],
            "open_termination": row["open_termination"],
            "micd_termination": row["micd_termination"],
            "open_token_id": row.get("open_token_id"),
            "micd_token_id": row.get("micd_token_id"),
            "open_margin_zplus": row.get("open_margin_zplus_micd_minus_open"),
            "z0_contribution": row.get("z0_contribution_micd_minus_open"),
            "minus_zminus_contribution": row.get("minus_zminus_contribution_micd_minus_open"),
            "final_micd_margin": row.get("final_micd_margin_micd_minus_open"),
            "dominant_contribution": row.get("dominant_contribution"),
            "negative_example_id": record["negative_example_id"],
        }
        token_rows.append(item)
    write_csv(out_dir / "first_divergence_contribution_14.csv", token_rows)
    counts = write_record(out_dir / "phase1_first_divergence_record.md", contribution_rows)
    write_readable_report(
        out_dir / "b_c_readable_qwen14.md",
        [r for r, _ in bc_pairs],
        contribution_rows,
        judge_rows,
        generation_tokenizer,
        args.generation_tokenizer,
    )
    (out_dir / "qwen14_judge_summary.json").write_text(json.dumps({
        "judge_model": args.judge_model,
        "source_run": str(RUN_DIR),
        "cases": len(judge_rows),
        "methods_per_case": len(METHODS),
        "judge_calls": len(judge_rows) * len(METHODS),
        "first_divergence": counts,
        "new_labels": {
            method: {label: sum(row["methods"][method]["label"] == label for row in judge_rows) for label in ("CORRECT", "INCORRECT", "REFUSAL", None)}
            for method in METHODS
        },
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"cases": len(judge_rows), "judge_calls": len(judge_rows) * len(METHODS), "first_divergence": counts, "output": str(out_dir)}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
