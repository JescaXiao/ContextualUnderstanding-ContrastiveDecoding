#!/usr/bin/env python3
"""Read-only exploratory analysis of context distance and saved MICD traces."""

import csv
import json
import math
import statistics
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "analysis/stage2_distance"
MODEL = Path("/mnt/data/xiaowenxi/models/contriever-msmarco")
INPUT = ROOT / "dataset/nq_dev_shard00_gold_context.tsv"
METHODS = ("random", "fixed", "fixed_permutation", "most_distant")
DIRS = {m: ROOT / "outputs" / ("stage2_" + m) for m in METHODS}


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


def finite(values):
    return [float(x) for x in values if x is not None and math.isfinite(float(x))]


def mean_or_none(values):
    values = finite(values)
    return statistics.mean(values) if values else None


def quantile(values, q):
    values = sorted(finite(values))
    if not values:
        return None
    pos = (len(values) - 1) * q
    lo, hi = math.floor(pos), math.ceil(pos)
    if lo == hi:
        return values[lo]
    return values[lo] + (values[hi] - values[lo]) * (pos - lo)


def correlations(x, y):
    x, y = np.asarray(finite(x)), np.asarray(finite(y))
    if len(x) < 3 or len(x) != len(y) or np.std(x) == 0 or np.std(y) == 0:
        return {"n": int(len(x)), "pearson_r": None, "pearson_p": None, "spearman_rho": None, "spearman_p": None}
    p_r = float(np.corrcoef(x, y)[0, 1])
    # Average ranks handle ties without requiring scipy.
    def rank(values):
        order = np.argsort(values, kind="mergesort")
        result = np.empty(len(values), dtype=float)
        i = 0
        while i < len(values):
            j = i + 1
            while j < len(values) and values[order[j]] == values[order[i]]:
                j += 1
            result[order[i:j]] = (i + j - 1) / 2.0 + 1.0
            i = j
        return result
    s_r = float(np.corrcoef(rank(x), rank(y))[0, 1])
    return {"n": int(len(x)), "pearson_r": p_r, "pearson_p": None, "spearman_rho": s_r, "spearman_p": None}


def encode_contexts(texts):
    import torch
    from transformers import AutoModel, AutoTokenizer
    tokenizer = AutoTokenizer.from_pretrained(str(MODEL), local_files_only=True)
    model = AutoModel.from_pretrained(str(MODEL), local_files_only=True).to("cuda" if torch.cuda.is_available() else "cpu").eval()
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


def load_records():
    records = {}
    for method, directory in DIRS.items():
        with (directory / "results.jsonl").open(encoding="utf-8") as f:
            rows = [json.loads(line) for line in f]
        if len(rows) != 100:
            raise ValueError(f"{method} has {len(rows)} rows, expected 100")
        for row in rows:
            records[(method, row["example_id"])] = row
    ids = [row["example_id"] for row in records["random", next(iter({k[1] for k in records if k[0] == 'random'}))]] if False else None
    per_method = {m: [r for (method, _), r in records.items() if method == m] for m in METHODS}
    reference = [r["example_id"] for r in per_method["random"]]
    if any([r["example_id"] for r in per_method[m]] != reference for m in METHODS[1:]):
        raise ValueError("Stage 2 methods do not use the same example_id order")
    return records, reference


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "figures").mkdir(exist_ok=True)
    records, example_ids = load_records()
    contexts = {}
    for method in METHODS:
        for example_id in example_ids:
            row = records[method, example_id]
            contexts[row["gold_ctx"]] = None
            contexts[row["c_minus"]] = None
    context_list = list(contexts)
    vectors = encode_contexts(context_list)
    context_vectors = {text: vectors[i] for i, text in enumerate(context_list)}

    sample_rows, step_rows = [], []
    for method in METHODS:
        for example_id in example_ids:
            row = records[method, example_id]
            cplus, cminus = row["gold_ctx"], row["c_minus"]
            similarity = float(np.dot(context_vectors[cplus], context_vectors[cminus]))
            distance = 1.0 - similarity
            trace = row["methods"]["micd"]
            with np.load(trace["trace_file"], allow_pickle=False) as data:
                zp_minus_zm = data["zp_minus_zm"].astype(np.float64)
                zp, zm = data["zp"].astype(np.float64), data["zm"].astype(np.float64)
            gold_aliases = trace.get("gold_aliases", [])
            gold_ids = gold_aliases[0].get("token_ids", []) if gold_aliases else []
            zplus_top = trace["topk"].get("zp", [])
            zminus_top = trace["topk"].get("zm", [])
            l2, l1, linf, overlap, gold_diff, gold_p_zp, gold_p_zm = [], [], [], [], [], [], []
            for step in range(zp_minus_zm.shape[0]):
                diff = zp_minus_zm[step]
                l2.append(float(np.linalg.norm(diff, ord=2)))
                l1.append(float(np.linalg.norm(diff, ord=1)))
                linf.append(float(np.max(np.abs(diff))))
                if step < len(zplus_top) and step < len(zminus_top):
                    overlap.append(len(set(zplus_top[step]["token_ids"]) & set(zminus_top[step]["token_ids"])) / max(len(zplus_top[step]["token_ids"]), 1))
                else:
                    overlap.append(None)
                gold_id = gold_ids[step] if step < len(gold_ids) else None
                if gold_id is None:
                    gold_diff.append(None); gold_p_zp.append(None); gold_p_zm.append(None)
                else:
                    gold_diff.append(float(diff[gold_id]))
                    def softmax_at(values, token):
                        shifted = values - np.max(values)
                        probs = np.exp(shifted); probs /= probs.sum()
                        return float(probs[token])
                    gold_p_zp.append(softmax_at(zp[step], gold_id))
                    gold_p_zm.append(softmax_at(zm[step], gold_id))
                step_rows.append({"example_id": example_id, "method": method, "step": step, "cosine_similarity": similarity,
                                  "cosine_distance": distance, "logit_l2": l2[-1], "logit_l1": l1[-1], "logit_linf": linf[-1],
                                  "top10_overlap": overlap[-1], "gold_token_id": gold_id if gold_id is not None else "unavailable",
                                  "gold_token_logit_diff": gold_diff[-1], "gold_probability_zp": gold_p_zp[-1], "gold_probability_zm": gold_p_zm[-1]})
            sample_rows.append({"example_id": example_id, "method": method, "cosine_similarity": similarity, "cosine_distance": distance,
                                "logit_l2_mean": mean_or_none(l2), "logit_l1_mean": mean_or_none(l1), "logit_linf_mean": mean_or_none(linf),
                                "top10_overlap_mean": mean_or_none(overlap), "gold_delta_zp_minus_zm_mean": mean_or_none(gold_diff),
                                "gold_probability_zp_mean": mean_or_none(gold_p_zp), "gold_probability_zm_mean": mean_or_none(gold_p_zm),
                                "correct": bool(trace.get("contains_answer", False)), "generation_steps": len(trace["generated_ids"]),
                                "gold_alignment": "canonical_alias_step_alignment" if gold_ids else "unavailable"})

    write_csv(OUT / "sample_metrics.csv", sample_rows)
    write_csv(OUT / "step_metrics.csv", step_rows)

    stats_rows, corr_rows = [], []
    for method in METHODS:
        rows = [r for r in sample_rows if r["method"] == method]
        distances = [r["cosine_distance"] for r in rows]
        stats_rows.append({"method": method, "N": len(rows), "mean": statistics.mean(distances), "std": statistics.stdev(distances),
                           "min": min(distances), "25%": quantile(distances, .25), "median": statistics.median(distances),
                           "75%": quantile(distances, .75), "max": max(distances)})
        for x_name, y_name in (("cosine_distance", "logit_l2_mean"), ("cosine_distance", "gold_delta_zp_minus_zm_mean"), ("cosine_distance", "top10_overlap_mean")):
            c = correlations([r[x_name] for r in rows], [r[y_name] for r in rows])
            corr_rows.append({"scope": method, "x": x_name, "y": y_name, **c})
    for x_name, y_name in (("cosine_distance", "logit_l2_mean"), ("cosine_distance", "gold_delta_zp_minus_zm_mean"), ("cosine_distance", "top10_overlap_mean")):
        c = correlations([r[x_name] for r in sample_rows], [r[y_name] for r in sample_rows])
        corr_rows.append({"scope": "pooled_400", "x": x_name, "y": y_name, **c})
    write_csv(OUT / "method_statistics.csv", stats_rows)
    write_csv(OUT / "correlations.csv", corr_rows)

    paired = []
    for example_id in example_ids:
        row = {"example_id": example_id}
        for method in METHODS:
            source = next(x for x in sample_rows if x["method"] == method and x["example_id"] == example_id)
            for key in ("cosine_distance", "cosine_similarity", "logit_l2_mean", "gold_delta_zp_minus_zm_mean", "top10_overlap_mean", "correct"):
                row[f"{key}_{method}"] = source[key]
        paired.append(row)
    write_csv(OUT / "paired_comparison.csv", paired)

    plots_available = False
    try:
        import matplotlib.pyplot as plt
        methods_display = ["random", "fixed", "fixed_permutation", "most_distant"]
        labels = ["Random", "Fixed", "Fixed + Permutation", "Most Distant"]
        def save_scatter(y, ylabel, filename):
            plt.figure(figsize=(8, 5))
            for method, label in zip(methods_display, labels):
                rows = [r for r in sample_rows if r["method"] == method and r[y] is not None]
                x = np.array([r["cosine_distance"] for r in rows], dtype=float); v = np.array([r[y] for r in rows], dtype=float)
                plt.scatter(x, v, s=16, alpha=.55, label=label)
                if len(x) > 1 and np.std(x) > 0:
                    coef = np.polyfit(x, v, 1); order = np.argsort(x)
                    plt.plot(x[order], np.polyval(coef, x[order]), linewidth=1)
            plt.xlabel("Contriever cosine distance: 1 - cosine similarity"); plt.ylabel(ylabel); plt.legend(); plt.tight_layout(); plt.savefig(OUT / "figures" / filename, dpi=160); plt.close()
        plt.figure(figsize=(8, 5)); plt.boxplot([[r["cosine_distance"] for r in sample_rows if r["method"] == m] for m in methods_display], labels=labels, showmeans=True); plt.ylabel("Cosine distance"); plt.xticks(rotation=18); plt.tight_layout(); plt.savefig(OUT / "figures/distance_by_method.png", dpi=160); plt.close()
        save_scatter("logit_l2_mean", "Mean ||z+ - z-||2 across decoding steps", "distance_vs_logit_l2.png")
        save_scatter("gold_delta_zp_minus_zm_mean", "Mean gold-token z+ - z-", "distance_vs_gold_delta.png")
        save_scatter("top10_overlap_mean", "Mean top-10 overlap", "distance_vs_topk_overlap.png")
        plots_available = True
    except Exception as exc:
        (OUT / "plot_error.txt").write_text(f"{type(exc).__name__}: {exc}\n", encoding="utf-8")

    report = ["# Stage 2 Context Distance Exploratory Analysis", "", "This analysis reads existing Stage 2 results and NPZ traces only. No Qwen3-8B inference was run.", "", "## Definitions", "", "- Embeddings: local `facebook/contriever-msmarco` checkpoint.", "- Pooling: attention-mask mean pooling followed by L2 normalization, matching the Stage 2 Most Distant implementation.", "- Distance: `1 - cosine_similarity`.", "- Gold token: the first/canonical alias token sequence saved in `gold_aliases[0].token_ids`; this is the existing trace alignment, not a new evaluation definition.", "- Logit metrics are computed from the saved full-vocabulary `zp_minus_zm`, `zp`, and `zm` arrays.", "", "## Distance distributions", "", "See `method_statistics.csv`." ]
    if plots_available:
        report.append("Figures are in `figures/`.")
    else:
        report.append("Figures were not generated because matplotlib is unavailable in the research environment; no package was installed.")
    for row in stats_rows:
        report.append(f"- {row['method']}: N={row['N']}, mean={row['mean']:.6f}, std={row['std']:.6f}, median={row['median']:.6f}, min={row['min']:.6f}, max={row['max']:.6f}.")
    report += ["", "## Correlations", "", "Pearson and Spearman values are descriptive correlations, not causal evidence. See `correlations.csv`. P-values are unavailable because scipy is not installed."]
    for row in corr_rows:
        report.append(f"- {row['scope']} `{row['x']}` vs `{row['y']}`: N={row['n']}, Pearson={row['pearson_r']}, p={row['pearson_p']}, Spearman={row['spearman_rho']}, p={row['spearman_p']}.")
    fixed = [r for r in sample_rows if r["method"] == "fixed"]; perm = [r for r in sample_rows if r["method"] == "fixed_permutation"]
    report += ["", "## Fixed versus Fixed + Permutation", "", f"Fixed distance mean={mean_or_none([r['cosine_distance'] for r in fixed]):.6f}; permutation distance mean={mean_or_none([r['cosine_distance'] for r in perm]):.6f}.", f"Fixed mean logit L2={mean_or_none([r['logit_l2_mean'] for r in fixed]):.6f}; permutation mean logit L2={mean_or_none([r['logit_l2_mean'] for r in perm]):.6f}.", f"Fixed mean gold delta={mean_or_none([r['gold_delta_zp_minus_zm_mean'] for r in fixed]):.6f}; permutation mean gold delta={mean_or_none([r['gold_delta_zp_minus_zm_mean'] for r in perm]):.6f}.", "These are paired descriptive comparisons; they do not establish why the values differ.", "", "## What this dataset can support", "", "The 400 records are sufficient to identify whether distance distributions and within-method correlations are worth follow-up. They are not sufficient to establish a causal effect of semantic distance, because the four c- constructions differ in more than one property and the gold-token alignment is operational.", "", "## Files", "", "- `sample_metrics.csv`: one row per example and method with step-aggregated metrics.", "- `step_metrics.csv`: one row per decoding step.", "- `correlations.csv`: pooled and per-method correlations.", "- `method_statistics.csv`: distance distribution statistics.", "- `paired_comparison.csv`: same-example comparison across methods."]
    (OUT / "summary.md").write_text("\n".join(report) + "\n", encoding="utf-8")
    print(json.dumps({"output_dir": str(OUT), "samples": len(sample_rows), "steps": len(step_rows), "methods": METHODS}, indent=2))


if __name__ == "__main__":
    main()
