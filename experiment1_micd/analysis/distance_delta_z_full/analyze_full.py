#!/usr/bin/env python3
"""Offline distance -> delta-z analysis for the existing Stage 2 traces."""

import csv
import json
import math
import statistics
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "analysis/distance_delta_z_full"
EMBEDDING_MODEL = Path("/mnt/data/xiaowenxi/models/contriever-msmarco")
METHODS = ("random", "fixed", "fixed_permutation", "most_distant")
LABELS = {"random": "Random", "fixed": "Fixed", "fixed_permutation": "Fixed + Permutation", "most_distant": "Most Distant"}


def write_csv(path, rows):
    fields = []
    for row in rows:
        for key in row:
            if key not in fields:
                fields.append(key)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def mean(values):
    values = [float(x) for x in values if x is not None and math.isfinite(float(x))]
    return statistics.mean(values) if values else None


def std(values):
    values = [float(x) for x in values if x is not None and math.isfinite(float(x))]
    return statistics.stdev(values) if len(values) > 1 else 0.0 if values else None


def quantile(values, q):
    values = sorted(float(x) for x in values)
    if not values:
        return None
    pos = (len(values) - 1) * q
    lo, hi = math.floor(pos), math.ceil(pos)
    return values[lo] if lo == hi else values[lo] + (values[hi] - values[lo]) * (pos - lo)


def corr(x, y):
    from scipy.stats import pearsonr, spearmanr
    pairs = [(float(a), float(b)) for a, b in zip(x, y) if a is not None and b is not None and math.isfinite(float(a)) and math.isfinite(float(b))]
    if len(pairs) < 3:
        return {"N": len(pairs), "pearson_r": None, "pearson_p": None, "spearman_rho": None, "spearman_p": None}
    a, b = zip(*pairs)
    p = pearsonr(a, b); s = spearmanr(a, b)
    return {"N": len(pairs), "pearson_r": float(p.statistic), "pearson_p": float(p.pvalue), "spearman_rho": float(s.statistic), "spearman_p": float(s.pvalue)}


def load_rows():
    records = {}
    ordered_ids = None
    for method in METHODS:
        path = ROOT / "outputs" / ("stage2_" + method) / "results.jsonl"
        with path.open(encoding="utf-8") as f:
            rows = [json.loads(line) for line in f]
        if len(rows) != 100:
            raise ValueError(f"{method}: expected 100 records, found {len(rows)}")
        ids = [row["example_id"] for row in rows]
        if ordered_ids is None:
            ordered_ids = ids
        elif ids != ordered_ids:
            raise ValueError(f"{method}: example_id order does not match Random")
        for row in rows:
            records[method, row["example_id"]] = row
    return records, ordered_ids


def encode_contexts(texts):
    import torch
    from transformers import AutoModel, AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(str(EMBEDDING_MODEL), local_files_only=True)
    model = AutoModel.from_pretrained(str(EMBEDDING_MODEL), local_files_only=True).to("cuda" if torch.cuda.is_available() else "cpu").eval()
    device = next(model.parameters()).device
    vectors = []
    with torch.inference_mode():
        for start in range(0, len(texts), 16):
            batch = tokenizer(texts[start:start + 16], padding=True, truncation=True, max_length=512, return_tensors="pt").to(device)
            hidden = model(**batch).last_hidden_state
            mask = batch["attention_mask"].unsqueeze(-1).to(hidden.dtype)
            pooled = (hidden * mask).sum(1) / mask.sum(1).clamp_min(1)
            vectors.append(torch.nn.functional.normalize(pooled, p=2, dim=1).cpu().numpy())
    del model
    return np.concatenate(vectors, axis=0)


def softmax_probability(values, token_id):
    shifted = values.astype(np.float64) - float(values.max())
    probs = np.exp(shifted); probs /= probs.sum()
    return float(probs[token_id])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    figures = OUT / "figures"; figures.mkdir(exist_ok=True)
    records, example_ids = load_rows()
    contexts = {}
    for method in METHODS:
        for example_id in example_ids:
            row = records[method, example_id]
            contexts[row["c_plus"]] = None; contexts[row["c_minus"]] = None
    context_texts = list(contexts)
    context_vectors = encode_contexts(context_texts)
    vectors = {text: context_vectors[i] for i, text in enumerate(context_texts)}

    step_rows, sample_rows = [], []
    for method in METHODS:
        for example_id in example_ids:
            row = records[method, example_id]
            similarity = float(np.dot(vectors[row["c_plus"]], vectors[row["c_minus"]]))
            distance = 1.0 - similarity
            trace = row["methods"]["micd"]
            with np.load(trace["trace_file"], allow_pickle=False) as data:
                delta = data["zp_minus_zm"].astype(np.float64)
                zp = data["zp"].astype(np.float64); zm = data["zm"].astype(np.float64)
            aliases = trace.get("gold_aliases", [])
            gold_ids = aliases[0].get("token_ids", []) if aliases else []
            zplus_top = trace["topk"]["zp"]; zminus_top = trace["topk"]["zm"]
            l2s=[]; l1s=[]; linfs=[]; overlaps=[]; gold_deltas=[]; gold_p_plus=[]; gold_p_minus=[]
            for step in range(delta.shape[0]):
                vec = delta[step]
                l2 = float(np.linalg.norm(vec, ord=2)); l1 = float(np.linalg.norm(vec, ord=1)); linf = float(np.max(np.abs(vec)))
                overlap = len(set(zplus_top[step]["token_ids"]) & set(zminus_top[step]["token_ids"])) / max(len(zplus_top[step]["token_ids"]), 1)
                gold_id = gold_ids[step] if step < len(gold_ids) else None
                gold_delta = float(vec[gold_id]) if gold_id is not None else None
                p_plus = softmax_probability(zp[step], gold_id) if gold_id is not None else None
                p_minus = softmax_probability(zm[step], gold_id) if gold_id is not None else None
                l2s.append(l2); l1s.append(l1); linfs.append(linf); overlaps.append(overlap); gold_deltas.append(gold_delta); gold_p_plus.append(p_plus); gold_p_minus.append(p_minus)
                step_rows.append({"example_id": example_id, "method": method, "step": step, "cosine_similarity": similarity, "cosine_distance": distance,
                                  "logit_l2": l2, "logit_l1": l1, "logit_linf": linf, "top10_overlap": overlap,
                                  "gold_token_id": gold_id if gold_id is not None else "unavailable", "gold_token_delta_z": gold_delta,
                                  "gold_probability_zp": p_plus, "gold_probability_zm": p_minus})
            sample_rows.append({"example_id": example_id, "method": method, "cosine_similarity": similarity, "cosine_distance": distance,
                                "mean_logit_l2": mean(l2s), "mean_logit_l1": mean(l1s), "mean_logit_linf": mean(linfs), "mean_top10_overlap": mean(overlaps),
                                "mean_gold_delta_z": mean(gold_deltas), "mean_abs_gold_delta_z": mean([abs(x) for x in gold_deltas if x is not None]),
                                "mean_gold_probability_zp": mean(gold_p_plus), "mean_gold_probability_zm": mean(gold_p_minus),
                                "correct": bool(trace.get("contains_answer", False)), "generation_steps": len(trace["generated_ids"]),
                                "gold_alignment": "canonical_alias_step_alignment" if gold_ids else "unavailable"})

    write_csv(OUT / "step_metrics.csv", step_rows); write_csv(OUT / "sample_metrics.csv", sample_rows)
    stats_rows=[]; correlation_rows=[]
    for method in METHODS:
        rows=[r for r in sample_rows if r["method"]==method]; distances=[r["cosine_distance"] for r in rows]
        stats_rows.append({"method":method,"N":len(rows),"mean":mean(distances),"std":std(distances),"min":min(distances),"25%":quantile(distances,.25),"median":statistics.median(distances),"75%":quantile(distances,.75),"max":max(distances)})
        for metric in ("mean_logit_l2","mean_logit_l1","mean_logit_linf","mean_gold_delta_z","mean_abs_gold_delta_z","mean_top10_overlap"):
            correlation_rows.append({"scope":method,"x":"cosine_distance","y":metric,**corr([r["cosine_distance"] for r in rows],[r[metric] for r in rows])})
    for metric in ("logit_l2","logit_l1","logit_linf","gold_token_delta_z","top10_overlap"):
        correlation_rows.append({"scope":"pooled_step_400x15","x":"cosine_distance","y":metric,**corr([r["cosine_distance"] for r in step_rows],[r[metric] for r in step_rows])})
    for metric in ("mean_logit_l2","mean_logit_l1","mean_logit_linf","mean_gold_delta_z","mean_abs_gold_delta_z","mean_top10_overlap"):
        correlation_rows.append({"scope":"pooled_sample_400","x":"cosine_distance","y":metric,**corr([r["cosine_distance"] for r in sample_rows],[r[metric] for r in sample_rows])})
    write_csv(OUT/"method_statistics.csv",stats_rows); write_csv(OUT/"correlations.csv",correlation_rows)

    paired=[]
    for example_id in example_ids:
        out={"example_id":example_id}
        for method in METHODS:
            row=next(x for x in sample_rows if x["example_id"]==example_id and x["method"]==method)
            for key in ("cosine_distance","cosine_similarity","mean_logit_l2","mean_logit_l1","mean_logit_linf","mean_gold_delta_z","mean_abs_gold_delta_z","mean_top10_overlap","correct"):
                out[f"{key}_{method}"]=row[key]
        paired.append(out)
    write_csv(OUT/"paired_comparison.csv",paired)

    min_d=min(r["cosine_distance"] for r in step_rows); max_d=max(r["cosine_distance"] for r in step_rows); width=.05
    start=math.floor(min_d/width)*width; end=math.ceil(max_d/width)*width
    bins=[]
    edge=start
    while edge < end - 1e-12:
        upper=edge+width; rows=[r for r in step_rows if edge <= r["cosine_distance"] < upper or (upper >= end-1e-12 and edge <= r["cosine_distance"] <= upper)]
        bins.append({"bin_left":edge,"bin_right":upper,"N":len(rows),"mean_distance":mean([r["cosine_distance"] for r in rows]),"mean_logit_l2":mean([r["logit_l2"] for r in rows]),"std_logit_l2":std([r["logit_l2"] for r in rows]),"sem_logit_l2":(std([r["logit_l2"] for r in rows])/math.sqrt(len(rows))) if rows else None,"mean_gold_delta_z":mean([r["gold_token_delta_z"] for r in rows]),"std_gold_delta_z":std([r["gold_token_delta_z"] for r in rows]),"mean_top10_overlap":mean([r["top10_overlap"] for r in rows])})
        edge=upper
    write_csv(OUT/"distance_bins.csv",bins)

    import matplotlib.pyplot as plt
    colors={"random":"tab:blue","fixed":"tab:orange","fixed_permutation":"tab:green","most_distant":"tab:red"}; markers={"random":"o","fixed":"s","fixed_permutation":"^","most_distant":"D"}
    def scatter(y, ylabel, filename):
        plt.figure(figsize=(9,6))
        for method in METHODS:
            rows=[r for r in step_rows if r["method"]==method and r[y] is not None]
            plt.scatter([r["cosine_distance"] for r in rows],[r[y] for r in rows],s=10,alpha=.22,c=colors[method],marker=markers[method],label=LABELS[method])
        plt.xlabel("cosine distance(c+, c-) = 1 - cosine similarity"); plt.ylabel(ylabel); plt.legend(); plt.grid(alpha=.2); plt.tight_layout(); plt.savefig(figures/filename,dpi=180); plt.close()
    scatter("logit_l2","||z+ - z-||2","distance_vs_delta_z_l2.png")
    scatter("gold_token_delta_z","gold-token Δz = z+(y) - z-(y)","distance_vs_gold_delta_z.png")
    scatter("top10_overlap","top-10 overlap(z+, z-)","distance_vs_topk_overlap.png")
    plt.figure(figsize=(9,6))
    for method in METHODS:
        rows=[r for r in step_rows if r["method"]==method]
        plt.scatter([r["cosine_distance"] for r in rows],[r["logit_l2"] for r in rows],s=12,alpha=.28,c=colors[method],marker=markers[method],label=LABELS[method])
    plt.xlabel("cosine distance(c+, c-)"); plt.ylabel("||z+ - z-||2"); plt.legend(); plt.grid(alpha=.2); plt.tight_layout(); plt.savefig(figures/"distance_vs_delta_z_by_method.png",dpi=180); plt.close()
    valid_bins=[b for b in bins if b["N"]>0]
    plt.figure(figsize=(9,6)); x=[b["mean_distance"] for b in valid_bins]; y=[b["mean_logit_l2"] for b in valid_bins]; e=[b["std_logit_l2"] for b in valid_bins]
    plt.errorbar(x,y,yerr=e,fmt="o-",capsize=3); plt.xlabel("distance bin mean"); plt.ylabel("mean ||z+ - z-||2 (error bars = SD)"); plt.grid(alpha=.2); plt.tight_layout(); plt.savefig(figures/"binned_distance_vs_delta_z.png",dpi=180); plt.close()

    report=["# Full Stage 2 Distance -> Δz Analysis","","This is an offline analysis of the existing 400 Stage 2 records only. No new Qwen3-8B inference was run.","","## Scope","","- Effective NQ dataset: 597 valid examples.","- Available for this analysis: 4 methods × 100 shared example_ids = 400 records.","- Decoding-step rows: 5974.","- The remaining 497 examples × 4 methods = 1988 Qwen3-8B inferences have not been run.","- Embedding: local Contriever-MS MARCO; attention-mask mean pooling, L2 normalization, cosine distance = 1 - cosine similarity.","- Gold token: existing canonical alias token alignment from `gold_aliases[0].token_ids`.","","## Distance distributions",""]
    for r in stats_rows: report.append(f"- {r['method']}: N={r['N']}, mean={r['mean']:.6f}, std={r['std']:.6f}, median={r['median']:.6f}, range=[{r['min']:.6f}, {r['max']:.6f}].")
    report += ["","## Correlations","","P-values are computed with scipy. These are exploratory correlations and are not causal estimates."]
    for r in correlation_rows:
        if r["y"] in ("logit_l2","gold_token_delta_z","top10_overlap") or r["scope"]=="pooled_sample_400":
            report.append(f"- {r['scope']} distance vs {r['y']}: N={r['N']}, Pearson r={r['pearson_r']:.6f} (p={r['pearson_p']:.4g}), Spearman rho={r['spearman_rho']:.6f} (p={r['spearman_p']:.4g}).")
    fixed=[r for r in sample_rows if r["method"]=="fixed"]; perm=[r for r in sample_rows if r["method"]=="fixed_permutation"]
    report += ["","## Fixed vs Fixed + Permutation","",f"Mean distance: Fixed={mean([r['cosine_distance'] for r in fixed]):.6f}; Permutation={mean([r['cosine_distance'] for r in perm]):.6f}.",f"Mean sample-level ||Δz||2: Fixed={mean([r['mean_logit_l2'] for r in fixed]):.6f}; Permutation={mean([r['mean_logit_l2'] for r in perm]):.6f}.",f"Mean sample-level gold Δz: Fixed={mean([r['mean_gold_delta_z'] for r in fixed]):.6f}; Permutation={mean([r['mean_gold_delta_z'] for r in perm]):.6f}.","","## Interpretation limits","","- The four methods produce different distance ranges, so pooled correlations may reflect method composition; method-wise correlations are reported separately.","- A distance/logit correlation does not establish that semantic distance causes the logit change.","- This analysis cannot be generalized to all 597 valid examples because 1988 full-model inferences are missing.","- Gold-token values use the existing canonical-alias step alignment and are not teacher-forced causal measurements.","","## Figures","","- `distance_vs_delta_z_l2.png`: one point per decoding step.","- `distance_vs_gold_delta_z.png`: valid aligned gold-token steps.","- `distance_vs_topk_overlap.png`: one point per decoding step.","- `distance_vs_delta_z_by_method.png`: same observations with method markers/colors.","- `binned_distance_vs_delta_z.png`: fixed-width distance bins; error bars are standard deviation."]
    (OUT/"summary.md").write_text("\n".join(report)+"\n",encoding="utf-8")
    (OUT/"README.md").write_text("# Distance -> Δz Full Analysis\n\nOffline analysis of the existing 400 Stage 2 traces. It does not run Qwen3-8B.\n\nThe remaining 497 valid NQ examples and 1988 corresponding method runs are outside this analysis.\n",encoding="utf-8")
    print(json.dumps({"records":len(sample_rows),"step_rows":len(step_rows),"output":str(OUT)},indent=2))


if __name__ == "__main__":
    main()
