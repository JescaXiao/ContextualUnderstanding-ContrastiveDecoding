#!/usr/bin/env python3
"""Experiment 2: reproducible random unrelated gold context, without full logits."""

import argparse
import csv
import json
import re
import unicodedata
from pathlib import Path

from config import ExperimentConfig, METHODS
from run import _dtype, answer_from_ids, generate_trace, load_rows
from single_example import answer_prompt, exact_match


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument("--input-file", default="dataset/nq_dev_shard00_gold_context.tsv")
    p.add_argument("--model-name", default=ExperimentConfig.model_name)
    p.add_argument("--output-dir", default="outputs/experiment2_random_cminus_20260916")
    p.add_argument("--sample-size", type=int, default=100)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--selection-seed", type=int, default=2023)
    p.add_argument("--top-k", type=int, default=10)
    p.add_argument("--max-new-tokens", type=int, default=15)
    p.add_argument("--max-input-tokens", type=int, default=2048)
    p.add_argument("--alpha", type=float, default=1.0)
    p.add_argument("--device", default="cuda")
    p.add_argument("--dtype", default="bfloat16", choices=("float32", "float16", "bfloat16"))
    p.add_argument("--smoke-only", action="store_true")
    return p.parse_args()


def attach_random_contexts(rows, seed):
    import random

    if len(rows) < 2:
        raise ValueError("At least two valid NQ examples are required")
    rng = random.Random(seed)
    for i, row in enumerate(rows):
        candidates = [j for j, other in enumerate(rows)
                      if j != i and other["question"] != row["question"]
                      and other["gold_context"] != row["gold_context"]]
        if not candidates:
            raise ValueError(f"No valid random c- for row {i}")
        j = rng.choice(candidates)
        row["negative_example_index"] = j
        row["negative_example_id"] = rows[j].get("example_id")
        row["negative_question"] = rows[j]["question"]
        row["negative_context"] = rows[j]["gold_context"]


def normalized(text):
    text = str(text).lower().strip()
    text = re.sub(r"\s+", " ", text)
    text = "".join(ch for ch in text if not unicodedata.category(ch).startswith("P"))
    return re.sub(r"\s+", " ", text).strip()


def add_method_fields(trace, tokenizer, answers):
    answer = answer_from_ids(tokenizer, trace["generated_ids"])
    trace["answer"] = answer
    trace["normalized_answer"] = normalized(answer)
    trace["exact_match"] = exact_match(answer, answers)
    trace["contains_answer"] = any(normalized(a) in normalized(answer) for a in answers)
    for key in ("cad", "micd"):
        selected = []
        for token_id, item in zip(trace["generated_ids"], trace["contrastive_topk"][key]):
            match = next((x for x in item["token_ids"] if x == token_id), None)
            if match is None:
                selected.append({"token_id": token_id, "token": tokenizer.convert_ids_to_tokens(token_id),
                                 "score": None, "probability": None})
            else:
                pos = item["token_ids"].index(match)
                selected.append({"token_id": token_id, "token": item["tokens"][pos],
                                 "score": item["scores"][pos], "probability": item["probabilities"][pos]})
        trace[f"{key}_selected_tokens"] = selected
    return trace


def numpy_topk(values, tokenizer, k):
    import numpy as np
    ids = np.argpartition(values, -min(k, values.shape[-1]))[-min(k, values.shape[-1]):]
    ids = ids[np.argsort(values[ids])[::-1]]
    shifted = values.astype(np.float64) - values.max()
    probs = np.exp(shifted); probs /= probs.sum()
    return {"token_ids": [int(i) for i in ids],
            "tokens": [tokenizer.convert_ids_to_tokens(int(i)) for i in ids],
            "scores": [float(values[i]) for i in ids],
            "probabilities": [float(probs[i]) for i in ids]}


def enrich_topk(trace, arrays, tokenizer, k, alpha):
    """Add score-bearing top-k for all distributions, then allow arrays to be discarded."""
    for name in ("zp_minus_z0", "zp_minus_zm", "cad", "micd"):
        trace["topk"].setdefault(name, [])
    for step in range(arrays["z0"].shape[0]):
        z0, zp, zm = arrays["z0"][step], arrays["zp"][step], arrays["zm"][step]
        values = {
            "z0": z0, "zp": zp, "zm": zm,
            "zp_minus_z0": zp - z0, "zp_minus_zm": zp - zm,
            "cad": (1 + alpha) * zp - alpha * z0,
            "micd": z0 + alpha * (zp - zm),
        }
        for name, value in values.items():
            item = numpy_topk(value, tokenizer, k)
            if name in ("zp_minus_z0", "zp_minus_zm", "cad", "micd"):
                trace["topk"][name].append(item)
            else:
                trace["topk"][name][step] = item
    return trace


def write_csvs(out, records):
    with (out / "topk_analysis.csv").open("w", newline="", encoding="utf-8") as f:
        fields = ["index", "example_id", "method", "step", "distribution", "rank", "token_id", "decoded_token", "score", "probability"]
        w = csv.DictWriter(f, fieldnames=fields); w.writeheader()
        for r in records:
            for method in METHODS:
                for step in range(len(r["methods"][method]["generated_ids"])):
                    for dist in ("z0", "zp", "zm"):
                        for rank, (tid, token, prob) in enumerate(zip(
                            r["methods"][method]["topk"][dist][step]["token_ids"],
                            r["methods"][method]["topk"][dist][step]["tokens"],
                            r["methods"][method]["topk"][dist][step]["probabilities"]), 1):
                            w.writerow({"index":r["index"],"example_id":r["example_id"],"method":method,"step":step,"distribution":dist,"rank":rank,"token_id":tid,"decoded_token":token,"score":None,"probability":prob})
                    for dist in ("zp_minus_z0", "zp_minus_zm", "cad", "micd"):
                        item = r["methods"][method]["topk"][dist][step]
                        for rank,(tid,token,score,prob) in enumerate(zip(item["token_ids"],item["tokens"],item["scores"],item["probabilities"]),1):
                            w.writerow({"index":r["index"],"example_id":r["example_id"],"method":method,"step":step,"distribution":dist,"rank":rank,"token_id":tid,"decoded_token":token,"score":score,"probability":prob})

    with (out / "token_analysis.csv").open("w", newline="", encoding="utf-8") as f:
        fields=["index","example_id","step","closed_token","open_token","cad_token","micd_token","cad_score","cad_probability","micd_score","micd_probability"]
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
        for r in records:
            for step in range(len(r["methods"]["micd"]["generated_ids"])):
                vals={m:r["methods"][m]["selected_tokens"][step] for m in METHODS}
                c=r["methods"]["cad"]["cad_selected_tokens"][step]; m=r["methods"]["micd"]["micd_selected_tokens"][step]
                w.writerow({"index":r["index"],"example_id":r["example_id"],"step":step,
                            "closed_token":json.dumps(vals["closed_book"],ensure_ascii=False),"open_token":json.dumps(vals["open_book"],ensure_ascii=False),
                            "cad_token":json.dumps(vals["cad"],ensure_ascii=False),"micd_token":json.dumps(vals["micd"],ensure_ascii=False),
                            "cad_score":c["score"],"cad_probability":c["probability"],"micd_score":m["score"],"micd_probability":m["probability"]})


def write_summary(out, records, args):
    summary={m:{"samples":len(records),"exact_match":sum(r["methods"][m]["exact_match"] for r in records),"contains_answer":sum(r["methods"][m]["contains_answer"] for r in records)} for m in METHODS}
    for m in METHODS:
        summary[m]["accuracy"]=summary[m]["exact_match"]/len(records)
    def pair(a,b):
        return {"a_correct_b_wrong":sum(r["methods"][a]["exact_match"] and not r["methods"][b]["exact_match"] for r in records),
                "a_wrong_b_correct":sum(not r["methods"][a]["exact_match"] and r["methods"][b]["exact_match"] for r in records),
                "both_correct":sum(r["methods"][a]["exact_match"] and r["methods"][b]["exact_match"] for r in records),
                "both_wrong":sum(not r["methods"][a]["exact_match"] and not r["methods"][b]["exact_match"] for r in records)}
    metrics={"dataset":"NQ","model":args.model_name,"sample_size":len(records),"alpha":args.alpha,"seed":args.seed,
             "selection_seed":args.selection_seed,"c_plus":"gold_ctx","c_minus":"random another valid NQ example gold_context",
             "methods":summary,"micd_vs_open_book":pair("micd","open_book"),"cad_vs_open_book":pair("cad","open_book"),
             "unique_negative_example_ids":len({r["negative_example_id"] for r in records}),
             "negative_same_as_current":sum(r["negative_example_id"]==r["example_id"] for r in records),
             "negative_context_same_as_c_plus":sum(r["negative_context"]==r["gold_ctx"] for r in records)}
    (out/"metrics_summary.json").write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=["# Experiment 2: Random c-","",f"Model: {args.model_name}","Dataset: NQ",f"Sample size: {len(records)}",f"Alpha: {args.alpha}",f"Seed: {args.seed}",f"Selection seed: {args.selection_seed}","","c+: gold context","c-: random unrelated passage","","## Overall results","","| Method | Exact Match | Accuracy |","|---|---:|---:|"]
    for m in METHODS: lines.append(f"| {m} | {summary[m]['exact_match']}/{len(records)} | {summary[m]['accuracy']:.2%} |")
    lines += ["","## c- checks",f"Unique negative_example_id: {metrics['unique_negative_example_ids']}",f"negative_example_id == example_id: {metrics['negative_same_as_current']}",f"c- == c+: {metrics['negative_context_same_as_c_plus']}","","## Pairwise exact-match counts"]
    for name,key in [("MICD vs Open-book","micd_vs_open_book"),("CAD vs Open-book","cad_vs_open_book")]:
        x=metrics[key]; lines += [f"### {name}",f"- first method correct, Open-book wrong: {x['a_correct_b_wrong']}",f"- first method wrong, Open-book correct: {x['a_wrong_b_correct']}",f"- both correct: {x['both_correct']}",f"- both wrong: {x['both_wrong']}"]
    previous = Path("outputs/experiment1_formal_20260915/results.jsonl")
    old_by_source = {}
    if previous.exists():
        with previous.open(encoding="utf-8") as f:
            old_by_source = {x["source_example_index"]: x for x in map(json.loads, f)}
    paired = {m: 0 for m in METHODS}
    paired_n = 0
    for r in records:
        old = old_by_source.get(r["source_example_index"])
        if old is None:
            continue
        paired_n += 1
        for m in METHODS:
            if exact_match(old["methods"][m]["answer"], r["gold_answers"]):
                paired[m] += 1
    lines += ["","## Experiment 1 comparison","",f"The 100 examples are selected from Experiment 1's fixed 300-example pool; paired source rows found: {paired_n}/100.","","| Method | Fixed c- EM (same rows) | Random c- EM | Difference |","|---|---:|---:|---:|"]
    for m in METHODS:
        old_text = f"{paired[m]}/{paired_n} ({paired[m]/paired_n:.2%})" if paired_n else "unavailable"
        diff = summary[m]["accuracy"] - paired[m]/paired_n if paired_n else None
        lines.append(f"| {m} | {old_text} | {summary[m]['exact_match']}/100 ({summary[m]['accuracy']:.2%}) | {diff:+.2%} |" if diff is not None else f"| {m} | {old_text} | {summary[m]['exact_match']}/100 ({summary[m]['accuracy']:.2%}) | unavailable |")
    (out/"summary.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    return metrics


def run(args):
    import random
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer
    if args.sample_size != 100 or args.alpha != 1.0: raise ValueError("Experiment 2 requires sample_size=100 and alpha=1.0")
    if args.model_name != ExperimentConfig.model_name: raise ValueError("Experiment 2 is fixed to Qwen3-8B")
    if args.device.startswith("cuda") and not torch.cuda.is_available(): raise RuntimeError("CUDA unavailable")
    rows=load_rows(args.input_file)
    # Reproduce Experiment 1's fixed 300-row pool, then choose 100 from that pool.
    fixed_rng=random.Random(args.selection_seed)
    fixed=rows if len(rows)<=300 else fixed_rng.sample(rows,300)
    for i,row in enumerate(rows): row["source_example_index"]=i
    attach_random_contexts(rows,args.seed)
    selected_pool={id(r):r for r in fixed}
    selected_pool=list(selected_pool.values())
    selected_rng=random.Random(args.seed)
    selected=selected_rng.sample(selected_pool,args.sample_size)
    if args.smoke_only:
        for r in selected[:5]: print(json.dumps({"example_id":r.get("example_id"),"question":r["question"],"c_plus":r["gold_context"],"negative_example_id":r["negative_example_id"],"c_minus":r["negative_context"]},ensure_ascii=False))
        return
    tokenizer=AutoTokenizer.from_pretrained(args.model_name,local_files_only=True); tokenizer.truncation_side="left"
    if tokenizer.pad_token_id is None: tokenizer.pad_token=tokenizer.eos_token
    model=AutoModelForCausalLM.from_pretrained(args.model_name,torch_dtype=_dtype(torch,args.dtype),local_files_only=True).to(args.device).eval()
    # Keep full logits only in RAM long enough to derive difference top-k; never write them.
    cfg=ExperimentConfig(model_name=args.model_name,dataset="NQ",alpha=args.alpha,sample_size=100,seed=args.seed,top_k=args.top_k,max_new_tokens=args.max_new_tokens,device=args.device,dtype=args.dtype,max_input_tokens=args.max_input_tokens,save_full_logits="all")
    out=Path(args.output_dir)
    if out.exists() and any(out.iterdir()): raise FileExistsError(f"Refusing to overwrite non-empty directory: {out}")
    out.mkdir(parents=True, exist_ok=True); records=[]
    for index,row in enumerate(selected):
        streams={"base":answer_prompt(tokenizer,row["question"]),"relevant":answer_prompt(tokenizer,row["question"],row["gold_context"]),"irrelevant":answer_prompt(tokenizer,row["question"],row["negative_context"])}
        record={"index":index,"source_example_index":row["source_example_index"],"example_id":row.get("example_id"),"negative_example_id":row["negative_example_id"],"negative_question":row["negative_question"],"question":row["question"],"gold_answers":row["answers_list"],"gold_ctx":row["gold_context"],"c_plus":row["gold_context"],"negative_context":row["negative_context"],"c_minus":row["negative_context"],"seed":args.seed,"alpha":args.alpha,"methods":{}}
        for method in METHODS:
            trace=generate_trace(model,tokenizer,streams,row["answers_list"],method,cfg,torch)
            arrays=trace.pop("full_logits")
            trace=enrich_topk(trace,arrays,tokenizer,args.top_k,args.alpha)
            trace=add_method_fields(trace,tokenizer,row["answers_list"]); trace["trace_file"]=None
            record["methods"][method]=trace
        records.append(record)
    with (out/"results.jsonl").open("w",encoding="utf-8") as f:
        for r in records: f.write(json.dumps(r,ensure_ascii=False)+"\n")
    write_csvs(out,records); metrics=write_summary(out,records,args)
    (out/"metadata.json").write_text(json.dumps({"dataset":"NQ","model":args.model_name,"sample_size":100,"alpha":args.alpha,"seed":args.seed,"selection_seed":args.selection_seed,"top_k":args.top_k,"max_new_tokens":args.max_new_tokens,"max_input_tokens":args.max_input_tokens,"dtype":args.dtype,"enable_thinking":False,"do_sample":False,"temperature":0,"save_full_logits":"none","fixed_300_pool":True},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(metrics,ensure_ascii=False,indent=2))


if __name__ == "__main__": run(parse_args())
