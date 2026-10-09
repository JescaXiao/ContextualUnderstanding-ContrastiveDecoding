#!/usr/bin/env python3
"""Generate only the saved c- / z- branch continuations for 29 cases.

The original clean-150 run is not rerun. For each saved step-0 divergence,
the c- branch starts with argmax(z-) at that prompt and then continues with
ordinary greedy decoding under question+c-. This is a diagnostic continuation,
not a new four-way experiment.
"""

import argparse
import csv
import json
from pathlib import Path

import numpy as np


SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parents[1]
RUN_DIR = PROJECT_ROOT / "outputs" / "clean_baseline_150_v2_20260927"
SOURCE = SCRIPT_DIR / "negative_dominant_continuations" / "negative_dominant_continuations.jsonl"
OUTPUT_DIR = SCRIPT_DIR / "negative_dominant_continuations"
MAX_NEW_TOKENS = 64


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


def next_logits(model, encoded):
    return model(**encoded).logits[:, -1, :].float()[0]


def continue_negative(model, encoded, first_token, tokenizer, torch):
    device = encoded["input_ids"].device
    ids = [int(first_token)]
    append_token(encoded, int(first_token), device, torch)
    if first_token == tokenizer.eos_token_id:
        return ids, "eos"
    with torch.inference_mode():
        for _ in range(1, MAX_NEW_TOKENS):
            token_id = int(torch.argmax(next_logits(model, encoded)).item())
            ids.append(token_id)
            append_token(encoded, token_id, device, torch)
            if token_id == tokenizer.eos_token_id:
                return ids, "eos"
    return ids, "max_new_tokens"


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
    args = parser.parse_args()

    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    import sys

    sys.path.insert(0, str(PROJECT_ROOT))
    from clean_baseline_150 import short_answer_prompt  # noqa: E402

    rows = [json.loads(line) for line in SOURCE.read_text(encoding="utf-8").splitlines() if line.strip()]
    results = {
        json.loads(line)["example_id"]: json.loads(line)
        for line in (RUN_DIR / "results.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    }
    tokenizer = AutoTokenizer.from_pretrained(args.model_name, local_files_only=True)
    tokenizer.truncation_side = "left"
    if tokenizer.pad_token_id is None:
        tokenizer.pad_token = tokenizer.eos_token
    model = AutoModelForCausalLM.from_pretrained(
        args.model_name,
        torch_dtype=torch.bfloat16,
        local_files_only=True,
    ).to(args.device).eval()

    output = []
    for number, row in enumerate(rows, start=1):
        record = results[row["example_id"]]
        trace_path = Path(record["methods"]["micd"]["trace_file"])
        if not trace_path.is_absolute():
            trace_path = PROJECT_ROOT / trace_path
        with np.load(trace_path, allow_pickle=False) as trace:
            zminus = trace["zm"][0].astype(np.float64)
            first_token = int(np.argmax(zminus))
            first_score = float(zminus[first_token])
            open_token_score = float(zminus[int(row["open_first_token_id"])])
            micd_token_score = float(zminus[int(row["micd_first_token_id"])])

        prompt = short_answer_prompt(tokenizer, record["question"], record["c_minus"])
        encoded = encode(tokenizer, prompt, args.device)
        ids, termination = continue_negative(model, encoded, first_token, tokenizer, torch)
        answer = tokenizer.decode(ids, skip_special_tokens=True).strip()
        output.append({
            "index": record["index"],
            "source_example_index": record["source_example_index"],
            "example_id": record["example_id"],
            "question": record["question"],
            "gold_answers": json.dumps(record["gold_answers"], ensure_ascii=False),
            "negative_example_id": record["negative_example_id"],
            "negative_question": record["c_minus_question"],
            "negative_first_token_id": first_token,
            "negative_first_token": tokenizer.decode([first_token], skip_special_tokens=False).replace("\n", "\\n"),
            "negative_first_token_zminus": first_score,
            "zminus_score_on_open_token": open_token_score,
            "zminus_score_on_micd_token": micd_token_score,
            "open_first_token": row["open_first_token"],
            "micd_first_token": row["micd_first_token"],
            "open_answer": record["methods"]["open_book"]["answer"],
            "micd_answer": record["methods"]["micd"]["answer"],
            "negative_branch_answer": answer,
            "negative_generation_length": len(ids),
            "negative_termination": termination,
            "negative_token_ids": json.dumps(ids),
        })
        print(f"{number}/{len(rows)} {record['example_id']}", flush=True)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    write_csv(OUTPUT_DIR / "negative_branch_continuations.csv", output)
    (OUTPUT_DIR / "negative_branch_continuations.jsonl").write_text(
        "\n".join(json.dumps(row, ensure_ascii=False) for row in output) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({"rows": len(output), "output_dir": str(OUTPUT_DIR)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
