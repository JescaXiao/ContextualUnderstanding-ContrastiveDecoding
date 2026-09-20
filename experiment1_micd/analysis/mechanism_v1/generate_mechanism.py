#!/usr/bin/env python3
"""Read-only mechanism analysis for completed Experiment 1/2 outputs."""

import csv
import json
import math
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
METHODS = ("closed_book", "open_book", "cad", "micd")
EXP1 = ROOT / "outputs/experiment1_formal_20260915"
EXP2 = ROOT / "outputs/experiment2_random_cminus_20260916"


def contains(answer, aliases):
    return any(str(alias).lower() in str(answer).lower() for alias in aliases)


def load_rows(path):
    with path.open(encoding="utf-8") as f:
        return [json.loads(x) for x in f]


def classify(row):
    open_ok = contains(row["methods"]["open_book"]["answer"], row["gold_answers"])
    micd_ok = contains(row["methods"]["micd"]["answer"], row["gold_answers"])
    if open_ok and micd_ok: return "A"
    if open_ok: return "B"
    if micd_ok: return "C"
    return "D"


def first_divergence(row):
    a = row["methods"]["open_book"]["generated_ids"]
    b = row["methods"]["micd"]["generated_ids"]
    for step, (x, y) in enumerate(zip(a, b)):
        if x != y:
            return step
    return None


def eos_info(data):
    selected = data.get("selected_tokens", [])
    if not selected:
        return False, None
    token = str(selected[-1].get("token", ""))
    is_eos = token in {"<|im_end|>", "<|endoftext|>", "<|eot_id|>"}
    return is_eos, token


def load_npz(row, method="open_book"):
    path = Path(row["methods"][method]["trace_file"])
    with np.load(path, allow_pickle=False) as data:
        return {key: data[key] for key in data.files}


def distributions(npz, step, alpha=1.0):
    z0, zp, zm = npz["z0"][step], npz["zp"][step], npz["zm"][step]
    return {"z0": z0, "zp": zp, "zm": zm, "zp_minus_z0": zp-z0,
            "zp_minus_zm": zp-zm, "micd": z0+alpha*(zp-zm),
            "cad": (1+alpha)*zp-alpha*z0}


def probability(values):
    shifted = values.astype(np.float64) - float(values.max())
    p = np.exp(shifted); p /= p.sum()
    return p


def value(values, token_id):
    p = probability(values)
    score = float(values[token_id])
    rank = int(np.count_nonzero(values > values[token_id]) + 1)
    return {"score": score, "probability": float(p[token_id]), "rank": rank}


def alias_gold_id(row, step):
    aliases = row["methods"]["micd"].get("gold_aliases", [])
    if not aliases or step >= len(aliases[0].get("token_ids", [])):
        return None, "unavailable"
    return int(aliases[0]["token_ids"][step]), "canonical_alias_step_alignment"


def fmt(value_):
    if value_ is None: return "unavailable"
    return value_


def raw_case_rows(exp_name, row, category):
    step = first_divergence(row)
    lengths = {m: len(row["methods"][m]["generated_ids"]) for m in METHODS}
    eos = {m: eos_info(row["methods"][m]) for m in METHODS}
    base = {"experiment": exp_name, "category": category, "index": row["index"], "source_example_index": row.get("source_example_index"),
            "example_id": row["example_id"], "question": row["question"], "gold_answers": json.dumps(row["gold_answers"], ensure_ascii=False),
            "first_divergence_step": step, "open_length": lengths["open_book"], "micd_length": lengths["micd"], "cad_length": lengths["cad"], "closed_length": lengths["closed_book"],
            "open_eos": eos["open_book"][0], "micd_eos": eos["micd"][0], "cad_eos": eos["cad"][0], "length_difference_open_micd": lengths["micd"]-lengths["open_book"],
            "gold_alignment": "unavailable" if step is None else alias_gold_id(row, step)[1]}
    if step is None:
        base.update({"open_token_id": "unavailable", "micd_token_id": "unavailable", "gold_token_id": "unavailable", "alignment_status": "no_token_divergence"})
        return [base]
    open_id = int(row["methods"]["open_book"]["generated_ids"][step])
    micd_id = int(row["methods"]["micd"]["generated_ids"][step])
    gold_id, alignment = alias_gold_id(row, step)
    npz = load_npz(row, "open_book")
    d = distributions(npz, step)
    rows=[]
    for label, token_id in (("gold", gold_id), ("open_selected", open_id), ("micd_selected", micd_id)):
        item = dict(base); item.update({"token_role": label, "token_id": token_id if token_id is not None else "unavailable", "alignment_status": alignment})
        if token_id is None:
            for name in ("z0","zp","zm","zp_minus_z0","zp_minus_zm","micd","cad"):
                item[f"{name}_score"] = "unavailable"; item[f"{name}_probability"] = "unavailable"; item[f"{name}_rank"] = "unavailable"
            item.update({"context_gain_zp_minus_z0":"unavailable","contrastive_gain_zp_minus_zm":"unavailable"})
        else:
            vals={name:value(arr,token_id) for name,arr in d.items()}
            for name, metrics in vals.items():
                item[f"{name}_score"] = metrics["score"]; item[f"{name}_probability"] = metrics["probability"]; item[f"{name}_rank"] = metrics["rank"]
            item["context_gain_zp_minus_z0"] = float(d["zp_minus_z0"][token_id])
            item["contrastive_gain_zp_minus_zm"] = float(d["zp_minus_zm"][token_id])
        rows.append(item)
    return rows


def margin_row(exp_name, row, category):
    step=first_divergence(row); result={"experiment":exp_name,"category":category,"index":row["index"],"source_example_index":row.get("source_example_index"),"example_id":row["example_id"],"first_divergence_step":step}
    if step is None:
        result.update({k:"unavailable" for k in ["gold_token_id","open_token_id","micd_token_id","M_open","M_micd","delta_M","gold_context_gain","gold_contrastive_gain","open_context_gain","open_contrastive_gain"]}); return result
    gold,_=alias_gold_id(row,step); open_id=int(row["methods"]["open_book"]["generated_ids"][step]); micd_id=int(row["methods"]["micd"]["generated_ids"][step])
    result.update({"gold_token_id":gold if gold is not None else "unavailable","open_token_id":open_id,"micd_token_id":micd_id})
    if gold is None:
        result.update({k:"unavailable" for k in ["M_open","M_micd","delta_M","gold_context_gain","gold_contrastive_gain","open_context_gain","open_contrastive_gain"]}); return result
    d=distributions(load_npz(row,"open_book"),step)
    result["M_open"]=float(d["zp"][gold]-d["zp"][open_id]); result["M_micd"]=float(d["micd"][gold]-d["micd"][open_id]); result["delta_M"]=result["M_micd"]-result["M_open"]
    for token,label in ((gold,"gold"),(open_id,"open")):
        result[f"{label}_context_gain"]=float(d["zp_minus_z0"][token]); result[f"{label}_contrastive_gain"]=float(d["zp_minus_zm"][token])
    return result


def stats(values):
    x=[float(v) for v in values if isinstance(v,(int,float)) and math.isfinite(float(v))]
    if not x: return {"n":0,"mean":"unavailable","median":"unavailable","sd":"unavailable","positive_fraction":"unavailable","values":[]}
    return {"n":len(x),"mean":statistics.mean(x),"median":statistics.median(x),"sd":statistics.stdev(x) if len(x)>1 else 0.0,"positive_fraction":sum(v>0 for v in x)/len(x),"values":x}


def write_csv(path, rows):
    fields=[]
    for row in rows:
        for key in row:
            if key not in fields: fields.append(key)
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore"); w.writeheader(); w.writerows(rows)


def exp2_direction(rows, categories):
    output=[]
    for row in rows:
        cat=classify(row)
        if cat not in categories: continue
        step=first_divergence(row); item={"experiment":"experiment2_random_cminus","category":cat,"index":row["index"],"example_id":row["example_id"],"first_divergence_step":step,"raw_logits":"unavailable"}
        item["open_length"]=len(row["methods"]["open_book"]["generated_ids"]); item["micd_length"]=len(row["methods"]["micd"]["generated_ids"])
        if step is not None:
            oi=row["methods"]["open_book"]["generated_ids"][step]; mi=row["methods"]["micd"]["generated_ids"][step]
            item.update({"open_token_id":oi,"micd_token_id":mi,"open_token":row["methods"]["open_book"]["selected_tokens"][step]["token"],"micd_token":row["methods"]["micd"]["selected_tokens"][step]["token"]})
            item["gold_token_id"]=alias_gold_id(row,step)[0] or "unavailable"
            for m in ("open_book","micd"):
                alias=row["methods"][m]["gold_aliases"][0].get("probabilities",{})
                for k in ("z0","zp","zm"):
                    vals=alias.get(k,[]); item[f"{m}_gold_{k}_probability"]=vals[step]["probability"] if step<len(vals) and vals[step] else "unavailable"
            for dist in ("cad","micd"):
                top=row["methods"]["micd"]["contrastive_topk"][dist][step]; token=mi if dist=="micd" else row["methods"]["cad"]["generated_ids"][step]
                if token in top["token_ids"]:
                    pos=top["token_ids"].index(token); item[f"{dist}_selected_score"]=top["scores"][pos]; item[f"{dist}_selected_probability"]=top["probabilities"][pos]
                else: item[f"{dist}_selected_score"]="not_in_top_k"; item[f"{dist}_selected_probability"]="not_in_top_k"
        output.append(item)
    return output


def main():
    out=ROOT/"analysis/mechanism_v1"; out.mkdir(parents=True,exist_ok=True)
    exp1=load_rows(EXP1/"results.jsonl"); exp2=load_rows(EXP2/"results.jsonl")
    groups={"A":[],"B":[],"C":[],"D":[]}; margins=[]; token_rows={"B":[],"C":[]}; first_rows=[]
    for row in exp1:
        cat=classify(row); groups[cat].append(row)
        first_rows.append({"experiment":"experiment1_fixed_cminus","category":cat,"index":row["index"],"source_example_index":row.get("source_example_index"),"example_id":row["example_id"],"first_divergence_step":first_divergence(row),"open_length":len(row["methods"]["open_book"]["generated_ids"]),"micd_length":len(row["methods"]["micd"]["generated_ids"]),"cad_length":len(row["methods"]["cad"]["generated_ids"]),"closed_length":len(row["methods"]["closed_book"]["generated_ids"]),"open_eos":eos_info(row["methods"]["open_book"])[0],"micd_eos":eos_info(row["methods"]["micd"])[0],"cad_eos":eos_info(row["methods"]["cad"])[0],"length_difference_open_micd":len(row["methods"]["micd"]["generated_ids"])-len(row["methods"]["open_book"]["generated_ids"]),"gold_alignment_status":alias_gold_id(row,first_divergence(row))[1] if first_divergence(row) is not None else "no_token_divergence"})
        if cat in ("A","B","C","D"):
            margins.append(margin_row("experiment1_fixed_cminus",row,cat))
            if cat in token_rows:
                token_rows[cat].extend(raw_case_rows("experiment1_fixed_cminus",row,cat))
    for cat in ("A","B","C","D"):
        for row in exp2:
            if classify(row)==cat:
                first_rows.append({"experiment":"experiment2_random_cminus","category":cat,"index":row["index"],"example_id":row["example_id"],"first_divergence_step":first_divergence(row),"open_length":len(row["methods"]["open_book"]["generated_ids"]),"micd_length":len(row["methods"]["micd"]["generated_ids"]),"cad_length":len(row["methods"]["cad"]["generated_ids"]),"closed_length":len(row["methods"]["closed_book"]["generated_ids"]),"open_eos":eos_info(row["methods"]["open_book"])[0],"micd_eos":eos_info(row["methods"]["micd"])[0],"cad_eos":eos_info(row["methods"]["cad"])[0],"length_difference_open_micd":len(row["methods"]["micd"]["generated_ids"])-len(row["methods"]["open_book"]["generated_ids"]),"gold_alignment_status":"stored gold alias alignment; raw logits unavailable"})
    write_csv(out/"first_divergence_cases.csv",first_rows)
    write_csv(out/"correction_token_analysis.csv",token_rows["C"])
    write_csv(out/"regression_token_analysis.csv",token_rows["B"])
    write_csv(out/"rank_probability_analysis.csv",token_rows["B"] + token_rows["C"])
    write_csv(out/"margin_analysis.csv",margins)
    write_csv(out/"length_eos_analysis.csv",first_rows)
    validation=exp2_direction(exp2,{"B","C"}); write_csv(out/"experiment2_validation.csv",validation)
    summary=[]
    for cat in ("A","B","C","D"):
        rs=groups[cat]; steps=[first_divergence(r) for r in rs]; steps=[x for x in steps if x is not None]
        summary.append({"experiment":"experiment1_fixed_cminus","category":cat,"n":len(rs),"first_divergence_n":len(steps),"first_divergence_mean":statistics.mean(steps) if steps else "unavailable","first_divergence_median":statistics.median(steps) if steps else "unavailable","step0_fraction":sum(x==0 for x in steps)/len(steps) if steps else "unavailable","mean_open_length":statistics.mean(len(r['methods']['open_book']['generated_ids']) for r in rs),"mean_micd_length":statistics.mean(len(r['methods']['micd']['generated_ids']) for r in rs),"micd_longer_fraction":sum(len(r['methods']['micd']['generated_ids'])>len(r['methods']['open_book']['generated_ids']) for r in rs)/len(rs) if rs else "unavailable","micd_eos_fraction":sum(eos_info(r['methods']['micd'])[0] for r in rs)/len(rs) if rs else "unavailable"})
    for cat in ("A","B","C","D"):
        rs=[r for r in exp2 if classify(r)==cat]; steps=[first_divergence(r) for r in rs]; steps=[x for x in steps if x is not None]
        summary.append({"experiment":"experiment2_random_cminus","category":cat,"n":len(rs),"first_divergence_n":len(steps),"first_divergence_mean":statistics.mean(steps) if steps else "unavailable","first_divergence_median":statistics.median(steps) if steps else "unavailable","step0_fraction":sum(x==0 for x in steps)/len(steps) if steps else "unavailable","mean_open_length":statistics.mean(len(r['methods']['open_book']['generated_ids']) for r in rs) if rs else "unavailable","mean_micd_length":statistics.mean(len(r['methods']['micd']['generated_ids']) for r in rs) if rs else "unavailable","micd_longer_fraction":sum(len(r['methods']['micd']['generated_ids'])>len(r['methods']['open_book']['generated_ids']) for r in rs)/len(rs) if rs else "unavailable","micd_eos_fraction":sum(eos_info(r['methods']['micd'])[0] for r in rs)/len(rs) if rs else "unavailable"})
    write_csv(out/"mechanism_summary.csv",summary)
    report=["# MICD mechanism analysis v1", "", "This is a read-only descriptive analysis. It uses the shared contains-answer evaluator from evaluation_v2. It does not establish a causal mechanism.", "", "## A. Direct observations", "", "- Experiment 1 C/B groups are defined as Open-book wrong/correct versus MICD correct/wrong under the shared substring evaluator.", "- At each Experiment 1 first-divergence step, raw NPZ logits are used directly; probabilities and ranks are computed from the full vocabulary.", "- The gold token is the token at the same decoding step from the canonical gold alias tokenizer sequence. This is an operational alignment, not proof that the model's free generation is teacher-forced onto the gold answer.", "- Experiment 2 has no full logits; only saved top-k probabilities and CAD/MICD top-k score/probability are used.", ""]
    for cat in ("B","C"):
        mr=[r for r in margins if r["category"]==cat]
        report.append(f"## {cat} group statistics\n")
        for key in ("M_open","M_micd","delta_M","gold_context_gain","gold_contrastive_gain","open_context_gain","open_contrastive_gain"):
            s=stats([r[key] for r in mr]); report.append(f"- {key}: n={s['n']}, mean={s['mean']}, median={s['median']}, sd={s['sd']}, positive_fraction={s['positive_fraction']}.")
        div=[r["first_divergence_step"] for r in mr if isinstance(r["first_divergence_step"],int)]
        report.append(f"- First divergence: n={len(div)}, steps={dict(sorted(Counter(div).items()))}.")
    report += ["", "## C/B versus A/D background", "", "- `margin_analysis.csv` includes all Experiment 1 groups. Statistics below use only rows with a reliable canonical gold-token alignment at first divergence."]
    for cat in ("A", "B", "C", "D"):
        mr=[r for r in margins if r["category"]==cat]
        delta=[float(r["delta_M"]) for r in mr if r["delta_M"] not in ("unavailable", "")]
        gc=[float(r["gold_context_gain"]) for r in mr if r["gold_context_gain"] not in ("unavailable", "")]
        gx=[float(r["gold_contrastive_gain"]) for r in mr if r["gold_contrastive_gain"] not in ("unavailable", "")]
        report.append(f"- {cat}: aligned margin rows delta_M n={len(delta)}, mean={statistics.mean(delta) if delta else 'unavailable'}, positive_fraction={sum(x>0 for x in delta)/len(delta) if delta else 'unavailable'}; gold context_gain mean={statistics.mean(gc) if gc else 'unavailable'}; gold contrastive_gain mean={statistics.mean(gx) if gx else 'unavailable'}.")
    report += ["", "## B. Statistical associations", "", "- The detailed C/B margin, rank, probability, and gain values are in `margin_analysis.csv`, `correction_token_analysis.csv`, and `regression_token_analysis.csv`.", "- `mechanism_summary.csv` compares first divergence and length/EOS statistics for A/B/C/D, not just C/B.", "- A positive delta_M means the MICD combined score margin for the aligned gold token over the Open-book-selected token is larger than the Open-book z+ margin at the first divergence step.", "- A positive gain means z+ is larger than the corresponding baseline direction for that token; it does not by itself imply selection.", "", "## C. Mechanism hypotheses consistent with the observations", "", "- If C has positive gold delta_M and positive gold contrastive/context gains relative to B, that pattern would be consistent with MICD improving the relative status of the aligned gold token.", "- If wrong-candidate gains are negative or smaller in C, that would be consistent with suppression of the Open-book candidate.", "- These are hypotheses consistent with the saved distributions, not proofs of causal mechanism.", "", "## D. Not established by these files", "", "- Experiment 2 cannot establish raw-logit directions outside stored top-k because full logits were not saved.", "- Canonical gold-token step alignment does not reveal what the model would have generated under gold-prefix teacher forcing.", "- First divergence association does not prove that the listed score change caused the final answer correction.", "- Unequal trajectory lengths and EOS make later-step paired comparisons unavailable when one method has stopped.", "", "## Next useful plots", "", "- C versus B distributions of delta_M and gold/wrong-token context_gain and contrastive_gain.", "- Gold rank change and probability change at first divergence.", "- First divergence step histograms for A/B/C/D.", "- Open/MICD length difference and EOS indicators by group.", "", "## Experiment 2 direction check", "", f"Experiment 2 C/B validation rows: {len(validation)}. Raw z0/z+/z- scores are marked unavailable; see `experiment2_validation.csv`."]
    (out/"mechanism_report.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    print(json.dumps({"output_dir":str(out),"exp1_counts":{c:len(groups[c]) for c in groups},"exp1_detailed_B":len(token_rows['B'])//3,"exp1_detailed_C":len(token_rows['C'])//3,"exp2_validation":len(validation)},ensure_ascii=False,indent=2))


if __name__ == "__main__": main()
