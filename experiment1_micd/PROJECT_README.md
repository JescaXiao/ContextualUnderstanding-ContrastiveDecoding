# Experiment Directory Guide

The main documentation is [README.md](README.md). This short guide explains
what is intentionally present in Git and what remains local.

## Tracked reproducibility files

- experiment runners: `run.py`, `clean_baseline_150.py`, `stage2_cminus.py`,
  `experiment2_random_cminus.py`, and `single_example.py`;
- NQ preprocessing: `prepare_nq.py`;
- deterministic sample manifests under `manifests/`;
- analysis scripts and concise Markdown/JSON summaries under `analysis/`;
- dataset format documentation under `dataset/README.md`.

## Local-only artifacts

The repository deliberately excludes model weights, Hugging Face caches,
original or prepared NQ data, `outputs/`, NPZ logits/traces, generated analysis
CSV tables, figures, logs, and checkpoints. They are reproducible artifacts,
not source files.

## Canonical clean-150 analysis

All current analysis of the shared-prompt 150-example run is consolidated in
`analysis/clean_baseline_150/`. Older same-Qwen and preliminary Qwen3-14B
reports were removed from the project tree because their B/C labels did not
separate answer status, correctness, and refusal.

The canonical directory contains:

- the corrected evaluator and first-divergence scripts;
- a concise evaluation report and machine-readable summary;
- the readable report for eight non-refusal B/C cases;
- reproducibility scripts for the independent Qwen3-14B-AWQ judge;
- a clearly marked historical negative-branch continuation artifact.

See `analysis/clean_baseline_150/README.md` before interpreting those files.

## Other analyses

- `analysis/distance_delta_z_2000/`: final 2,000-record distance analysis.
- `analysis/distance_delta_z_full/`: earlier 400-record version.
- `analysis/stage2_distance/`: Stage 2 exploratory distance analysis.
- `analysis/experiment_comparison/`: Stage 1/2 descriptive comparison.
- `analysis/mechanism_v1/`: earlier mechanism analysis on prior formal runs.
- `analysis/evaluation_v2/`: earlier evaluator comparison for Stage 1/2.

These are separate experiments and were not removed during the clean-150
cleanup.
