#!/usr/bin/env python3
"""Offline analysis of the 2,000 formal Stage 2 records."""

import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "distance_delta_z_full"))
import analyze_full as base

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "analysis/distance_delta_z_2000"
METHOD_DIRS = {
    "random": (ROOT / "outputs/stage2_random", ROOT / "outputs/distance_expand_500/stage2_random_new400"),
    "fixed": (ROOT / "outputs/stage2_fixed", ROOT / "outputs/distance_expand_500/stage2_fixed_new400"),
    "fixed_permutation": (ROOT / "outputs/stage2_fixed_permutation", ROOT / "outputs/distance_expand_500/stage2_fixed_permutation_new400"),
    "most_distant": (ROOT / "outputs/stage2_most_distant", ROOT / "outputs/distance_expand_500/stage2_most_distant_new400"),
}


def load_rows_2000():
    records = {}
    ordered_ids = None
    for method, dirs in METHOD_DIRS.items():
        rows = []
        for directory in dirs:
            with (directory / "results.jsonl").open(encoding="utf-8") as f:
                rows.extend(json.loads(line) for line in f)
        if len(rows) != 500:
            raise ValueError(f"{method}: expected 500 formal records, found {len(rows)}")
        ids = [str(row["example_id"]) for row in rows]
        if len(set(ids)) != 500:
            raise ValueError(f"{method}: duplicate example_id after merging old and new results")
        if ordered_ids is None:
            ordered_ids = ids
        elif ids != ordered_ids:
            raise ValueError(f"{method}: merged example_id order does not match Random")
        for row in rows:
            records[method, row["example_id"]] = row
    return records, ordered_ids


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    base.OUT = OUT
    base.load_rows = load_rows_2000
    base.main()

    for name in (
        "distance_vs_delta_z_l2",
        "distance_vs_gold_delta_z",
        "distance_vs_topk_overlap",
        "distance_vs_delta_z_by_method",
        "binned_distance_vs_delta_z",
    ):
        source = OUT / "figures" / f"{name}.png"
        target = OUT / "figures" / f"{name}_2000.png"
        if source.exists():
            source.rename(target)

    summary_path = OUT / "summary.md"
    summary = summary_path.read_text(encoding="utf-8")
    summary = summary.replace(
        "existing 400 Stage 2 records only", "existing 2,000 formal Stage 2 records only"
    ).replace("4 methods × 100 shared example_ids = 400 records.", "4 methods × 500 shared example_ids = 2,000 records.")
    summary = summary.replace("Available for this analysis: 4 methods × 100 shared example_ids = 400 records.", "Available for this analysis: 4 methods × 500 shared example_ids = 2,000 records.")
    summary = summary.replace("The remaining 497 examples × 4 methods = 1988 Qwen3-8B inferences have not been run.", "These 2,000 records combine the previous 400 records with 1,600 new formal records.")
    summary = summary.replace("4 methods × 100", "4 methods × 500").replace("400 Stage 2", "2,000 formal Stage 2")
    summary = summary.replace("pooled_step_400x15", "pooled_step_2000").replace("pooled_sample_400", "pooled_sample_2000")
    summary = summary.replace("Decoding-step rows: 5974.", "Decoding-step rows: 29,882.")
    summary = summary.replace("This analysis cannot be generalized to all 597 valid examples because 1988 full-model inferences are missing.", "This analysis cannot be generalized to all 597 valid examples; 97 examples per method remain outside this 500-example-per-method analysis.")
    summary = summary.replace("`distance_vs_delta_z_l2.png`", "`distance_vs_delta_z_l2_2000.png`")
    summary = summary.replace("`distance_vs_gold_delta_z.png`", "`distance_vs_gold_delta_z_2000.png`")
    summary = summary.replace("`distance_vs_topk_overlap.png`", "`distance_vs_topk_overlap_2000.png`")
    summary = summary.replace("`distance_vs_delta_z_by_method.png`", "`distance_vs_delta_z_by_method_2000.png`")
    summary = summary.replace("`binned_distance_vs_delta_z.png`", "`binned_distance_vs_delta_z_2000.png`")

    old_corr = ROOT / "analysis/distance_delta_z_full/correlations.csv"
    old_rows = list(csv.DictReader(old_corr.open(encoding="utf-8"))) if old_corr.exists() else []
    current_rows = list(csv.DictReader((OUT / "correlations.csv").open(encoding="utf-8")))
    wanted = {"pooled_step_400x15", "pooled_sample_400"}
    summary += "\n## Comparison with the previous 400-record analysis\n\n"
    summary += "The previous analysis used 400 formal records; this analysis uses 2,000 formal records. Correlations are descriptive and not causal.\n\n"
    for label, rows in (("Previous 400", old_rows), ("Current 2,000", current_rows)):
        summary += f"### {label}\n\n"
        for row in rows:
            if row.get("scope") in wanted and row.get("y") in {"logit_l2", "gold_token_delta_z", "top10_overlap"}:
                summary += f"- {row['scope']} distance vs {row['y']}: Pearson r={row['pearson_r']}, Spearman rho={row['spearman_rho']}, N={row['N']}.\n"
        summary += "\n"
    summary += "## Scope limits\n\n- These are 2,000 formal records, not all 597 valid NQ examples.\n- The analysis does not include smoke directories.\n- Correlation does not establish a causal effect of semantic distance.\n"
    summary_path.write_text(summary, encoding="utf-8")
    (OUT / "README.md").write_text(
        "# Distance -> Δz analysis (2,000 formal records)\n\n"
        "This directory contains an offline analysis of the previous 4×100 formal Stage 2 records merged with the 4×400 formal new-record outputs. Smoke directories are excluded. No Qwen3-8B inference was run.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
