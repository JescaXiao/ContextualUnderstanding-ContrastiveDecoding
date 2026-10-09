#!/usr/bin/env python3
"""Continue existing clean-150 paths from fixed first-step tokens.

This is a focused follow-up analysis. It reuses the existing clean-150
results and traces, fixes each selected Open-book/MICD token at step 0, and
only generates the remaining suffix. It never reruns the original four-way
experiment and never modifies its outputs.
"""

import argparse
import csv
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

import numpy as np

PROJECT_ROOT = Path(__file__).resolve().parents[2]
RUN_DIR = PROJECT_ROOT / "outputs" / "clean_baseline_150_v2_20260927"
SCRIPT_DIR = Path(__file__).resolve().parent
OUT_DIR = SCRIPT_DIR / "negative_dominant_continuations"
MAX_NEW_TOKENS = 64

sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(SCRIPT_DIR))
from clean_baseline_150 import short_answer_prompt  # noqa: E402
from first_divergence import contribution_row  # noqa: E402


def load_records():
    with (RUN_DIR / "results.jsonl").open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle]


def resolve_trace(record):
    path = Path(record["methods"]["micd"]["trace_file"])
    return path if path.is_absolute() else PROJECT_ROOT / path


def decode_answer(tokenizer, ids):
    return tokenizer.decode(ids, skip_special_tokens=True).strip()


def encode(tokenizer, text, device):
    item = tokenizer(
        text,
        return_tensors="pt",
        add_special_tokens=False,
        truncation=True,
        max_length=2048,
    )
    return {key: value.to(device) for key, value in item.items()}


def append_token(encoded, token_id, device, torch):
    encoded["input_ids"] = torch.cat(
        [encoded["input_ids"], torch.tensor([[token_id]], device=device)], dim=1
    )
    encoded["attention_mask"] = torch.cat(
        [encoded["attention_mask"], torch.ones((1, 1), dtype=torch.long, device=device)], dim=1
    )


def model_logits(model, encoded):
    return model(**encoded).logits[:, -1, :].float()[0]


def continue_open(model, encoded, fixed_token, tokenizer, torch):
    device = encoded["input_ids"].device
    ids = [int(fixed_token)]
    append_token(encoded, int(fixed_token), device, torch)
    if fixed_token == tokenizer.eos_token_id:
        return ids, "eos"
    with torch.inference_mode():
        for _ in range(1, MAX_NEW_TOKENS):
            scores = model_logits(model, encoded)
            token_id = int(torch.argmax(scores).item())
            ids.append(token_id)
            append_token(encoded, token_id, device, torch)
            if token_id == tokenizer.eos_token_id:
                return ids, "eos"
    return ids, "max_new_tokens"


def continue_micd(model, encoded, fixed_token, tokenizer, torch):
    device = next(iter(encoded.values()))["input_ids"].device
    ids = [int(fixed_token)]
    for item in encoded.values():
        append_token(item, int(fixed_token), device, torch)
    if fixed_token == tokenizer.eos_token_id:
        return ids, "eos"
    with torch.inference_mode():
        for _ in range(1, MAX_NEW_TOKENS):
            z0 = model_logits(model, encoded["base"])
            zp = model_logits(model, encoded["relevant"])
            zm = model_logits(model, encoded["irrelevant"])
            scores = z0 + zp - zm
            token_id = int(torch.argmax(scores).item())
            ids.append(token_id)
            for item in encoded.values():
                append_token(item, token_id, device, torch)
            if token_id == tokenizer.eos_token_id:
                return ids, "eos"
    return ids, "max_new_tokens"


def normalize(text):
    value = str(text).lower().strip()
    value = "".join(" " if char.isspace() else char for char in value)
    value = "".join(char for char in value if not unicodedata.category(char).startswith("P"))
    return re.sub(r"\s+", " ", value).strip()


REFUSAL_RE = re.compile(
    r"\b(?:cannot|can't|can not|unable to|don't know|do not know|does not mention|"
    r"doesn't mention|not mentioned|not provided|information is unavailable|"
    r"no information|not enough information|cannot be determined|not specified|"
    r"not stated)\b",
    re.IGNORECASE,
)
PREFIX_RE = re.compile(
    r"^(?:based on (?:the|this|the provided) (?:information|context|table)|"
    r"according to (?:the|this|the provided) (?:information|context|table)|"
    r"the (?:answer|provided context|context|information) (?:is|states|shows)|"
    r"as of (?:the|this|the provided)|in the (?:provided )?context|"
    r"from the (?:provided )?context)\b",
    re.IGNORECASE,
)


def behavior(text):
    if REFUSAL_RE.search(text):
        return "refusal"
    if PREFIX_RE.search(text) or ":" in text[:180]:
        return "opening_or_explanatory_prefix"
    return "normal_answering"


def strip_prefix(text):
    value = str(text).strip()
    value = re.sub(
        r"^(?:based on (?:the|this|the provided) (?:information|context|table),?\s*|"
        r"according to (?:the|this|the provided) (?:information|context|table),?\s*|"
        r"the (?:answer|provided context|context|information) (?:is|states|shows):?\s*)",
        "",
        value,
        flags=re.IGNORECASE,
    )
    return value.strip()


def difference_category(open_answer, micd_answer):
    if normalize(open_answer) == normalize(micd_answer):
        return "same_answer"
    if normalize(open_answer.replace("*", "")) == normalize(micd_answer.replace("*", "")):
        return "format_only"
    open_stripped = strip_prefix(open_answer)
    micd_stripped = strip_prefix(micd_answer)
    if normalize(open_stripped) == normalize(micd_stripped) and (
        open_stripped != open_answer.strip() or micd_stripped != micd_answer.strip()
    ):
        return "opening_explanation_prefix"
    open_refusal = behavior(open_answer) == "refusal"
    micd_refusal = behavior(micd_answer) == "refusal"
    if open_refusal != micd_refusal:
        return "refusal_change"
    return "answer_content_change"


def write_csv(path, rows):
    fields = []
    for row in rows:
        for key in row:
            if key not in fields:
                fields.append(key)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model-name", required=True)
    parser.add_argument("--device", default="cuda")
    parser.add_argument("--output-dir", default=str(OUT_DIR))
    args = parser.parse_args()

    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    records = load_records()
    rows = [contribution_row(record) for record in records]
    selected = [
        (record, row)
        for record, row in zip(records, rows)
        if row["first_divergence_step"] == 0 and row["first_divergence_kind"] == "token"
        and row.get("dominant_contribution") == "-z-"
    ]
    if not selected:
        raise ValueError("No step-0 -z- dominant cases found")

    tokenizer = AutoTokenizer.from_pretrained(args.model_name, local_files_only=True)
    tokenizer.truncation_side = "left"
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(
        args.model_name,
        torch_dtype=torch.bfloat16,
        local_files_only=True,
    ).to(args.device).eval()

    output_rows = []
    for number, (record, row) in enumerate(selected, start=1):
        print(f"Continuing case {number}/{len(selected)}: {record['example_id']}", flush=True)
        streams = {
            "base": short_answer_prompt(tokenizer, record["question"]),
            "relevant": short_answer_prompt(tokenizer, record["question"], record["c_plus"]),
            "irrelevant": short_answer_prompt(tokenizer, record["question"], record["c_minus"]),
        }
        with np.load(resolve_trace(record), allow_pickle=False) as trace:
            z0 = float(trace["z0"][0, int(row["open_token_id"])])
            zm = float(trace["zm"][0, int(row["open_token_id"])])
            z0_m = float(trace["z0"][0, int(row["micd_token_id"])])
            zm_m = float(trace["zm"][0, int(row["micd_token_id"])])

        open_encoded = encode(tokenizer, streams["relevant"], args.device)
        micd_encoded = {
            name: encode(tokenizer, text, args.device) for name, text in streams.items()
        }
        open_ids, open_term = continue_open(
            model, open_encoded, int(row["open_token_id"]), tokenizer, torch
        )
        micd_ids, micd_term = continue_micd(
            model, micd_encoded, int(row["micd_token_id"]), tokenizer, torch
        )
        open_answer = decode_answer(tokenizer, open_ids)
        micd_answer = decode_answer(tokenizer, micd_ids)
        saved_open = record["methods"]["open_book"]["answer"]
        saved_micd = record["methods"]["micd"]["answer"]
        output_rows.append({
            "index": record["index"],
            "source_example_index": record["source_example_index"],
            "example_id": record["example_id"],
            "question": record["question"],
            "gold_answers": json.dumps(record["gold_answers"], ensure_ascii=False),
            "negative_example_id": record["negative_example_id"],
            "first_divergence_step": row["first_divergence_step"],
            "open_first_token_id": row["open_token_id"],
            "open_first_token": tokenizer.decode([int(row["open_token_id"])], skip_special_tokens=False).replace("\n", "\\n"),
            "micd_first_token_id": row["micd_token_id"],
            "micd_first_token": tokenizer.decode([int(row["micd_token_id"])], skip_special_tokens=False).replace("\n", "\\n"),
            "open_margin_zplus": row["open_margin_zplus_micd_minus_open"],
            "z0_contribution": row["z0_contribution_micd_minus_open"],
            "minus_zminus_contribution": row["minus_zminus_contribution_micd_minus_open"],
            "final_micd_margin": row["final_micd_margin_micd_minus_open"],
            "open_selected_token_z0": z0,
            "open_selected_token_zminus": zm,
            "micd_selected_token_z0": z0_m,
            "micd_selected_token_zminus": zm_m,
            "open_answer": open_answer,
            "micd_answer": micd_answer,
            "saved_open_answer": saved_open,
            "saved_micd_answer": saved_micd,
            "open_matches_saved": open_answer == saved_open,
            "micd_matches_saved": micd_answer == saved_micd,
            "open_behavior": behavior(open_answer),
            "micd_behavior": behavior(micd_answer),
            "difference_category": difference_category(open_answer, micd_answer),
            "open_generation_length": len(open_ids),
            "micd_generation_length": len(micd_ids),
            "open_termination": open_term,
            "micd_termination": micd_term,
            "open_token_ids": json.dumps(open_ids),
            "micd_token_ids": json.dumps(micd_ids),
        })

    out_dir = Path(args.output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    write_csv(out_dir / "negative_dominant_continuations.csv", output_rows)
    (out_dir / "negative_dominant_continuations.jsonl").write_text(
        "\n".join(json.dumps(row, ensure_ascii=False) for row in output_rows) + "\n",
        encoding="utf-8",
    )
    category_counts = Counter(row["difference_category"] for row in output_rows)
    open_behavior_counts = Counter(row["open_behavior"] for row in output_rows)
    micd_behavior_counts = Counter(row["micd_behavior"] for row in output_rows)
    lines = [
        "# Step-0 `-z-`-dominant continuation analysis",
        "",
        "This analysis uses existing clean-150 NPZ logits to identify cases whose first Open-book/MICD token divergence occurs at step 0 and whose absolute `-z-` contribution is larger than the `z0` contribution. It then fixes those already-selected first tokens and generates only the remaining suffix with the original Qwen3-8B model, prompt, greedy decoding, bfloat16, and `max_new_tokens=64` settings.",
        "",
        "It does not rerun the original four-way experiment and does not modify `results.jsonl` or the original traces.",
        "",
        "## Selection",
        "",
        f"- Source run: `{RUN_DIR}`",
        f"- Selected cases: `{len(output_rows)}`",
        "- Selection: `first_divergence_step == 0`, token divergence, dominant contribution `-z-`.",
        "- Decomposition: `MICD margin = Open-book z+ margin + [z0(m)-z0(o)] + [-z-(m)+z-(o)]`.",
        "",
        "## Difference categories",
        "",
        "The behavior columns identify refusal-like or explanatory-prefix output. `difference_category` is a conservative comparison of the two complete continuations: exact same answer, formatting-only change, shared content with an opening prefix change, refusal change, or answer-content change.",
        "",
        "| Difference category | Count |",
        "|---|---:|",
    ]
    for category, count in sorted(category_counts.items()):
        lines.append(f"| {category} | {count} |")
    lines += [
        "",
        "## Output behavior",
        "",
        f"- Open-book behavior: `{dict(open_behavior_counts)}`",
        f"- MICD behavior: `{dict(micd_behavior_counts)}`",
        f"- Open continuation exactly matched the saved original answer: `{sum(bool(row['open_matches_saved']) for row in output_rows)}/{len(output_rows)}`.",
        f"- MICD continuation exactly matched the saved original answer: `{sum(bool(row['micd_matches_saved']) for row in output_rows)}/{len(output_rows)}`.",
        "",
        "## Interpretation boundary",
        "",
        "The `-z-` term is the larger score contribution to the first token switch by absolute two-token margin. The continuation table shows what that switch leads to in the answer trajectory; it does not by itself establish that the negative branch is semantically responsible for the final answer quality.",
        "",
        "Detailed rows are in `negative_dominant_continuations.csv`; token IDs and complete decoded answers are also preserved in `negative_dominant_continuations.jsonl`.",
        "",
    ]
    (out_dir / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({
        "selected_cases": len(output_rows),
        "difference_categories": dict(category_counts),
        "open_matches_saved": sum(bool(row["open_matches_saved"]) for row in output_rows),
        "micd_matches_saved": sum(bool(row["micd_matches_saved"]) for row in output_rows),
        "output_dir": str(out_dir),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
