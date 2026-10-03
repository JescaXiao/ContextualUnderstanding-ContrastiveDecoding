# MICD Reproduction: Experiment 1

This directory contains the independent NQ reproduction code built alongside
the original paper repository. It keeps the original repository's `src/`
unchanged and uses the current Transformers API for Qwen3.

## Fixed design

- Model: local `Qwen/Qwen3-8B`
- Dataset: Natural Questions (original annotations)
- `c+`: the current question's gold long-answer context
- `c-`: another context, selected by the configured Stage 1/Stage 2 strategy
- Alpha: `1.0`
- Decoding: greedy, `max_new_tokens=15`, `bfloat16`
- Qwen3 thinking mode: disabled

The current clean-150 baseline uses a fixed `c-` for every question: the gold
context of NQ example `-5501481664893105662` (question: `who proposed that
electrons behave like waves and particles`). It is a fixed-negative-context
condition, not a random-negative experiment. Stage 2 separately implements
random, fixed, fixed-permutation, and most-distant negative-context modes.

## Main entry points

- `prepare_nq.py`: convert original NQ JSONL or NQ Parquet into the TSV input.
- `run.py`: run Closed-book, Open-book, CAD, and MICD.
- `stage2_cminus.py`: run MICD with Random, Fixed, Fixed + Permutation, or Most Distant `c-`.
- `single_example.py`: readable single-question token-level analysis.
- `test_model.py`: local model/device smoke check.
- `clean_baseline_150.py`: shared short-answer-prompt comparison of
  Closed-book, Open-book, CAD, and MICD on the fixed 150-example manifest.

The analysis subdirectories contain read-only scripts and selected reports for
the completed evaluation and distance analyses. Generated CSV tables, figures,
full logits, and traces are intentionally excluded from Git.

## Reproduction prerequisites

Install the dependencies in the original repository's `environment.yml`,
then use a local Qwen3-8B directory and a local Contriever-MS MARCO directory
for Most Distant. Original NQ data is not bundled; see `dataset/README.md`.

Typical commands, from this directory:

```bash
python prepare_nq.py --input /path/to/nq-dev-00.jsonl.gz \
  --output dataset/nq_dev_gold_context.tsv --limit 300

python run.py --model-name /path/to/Qwen3-8B \
  --input-file dataset/nq_dev_gold_context.tsv \
  --output-dir outputs/experiment1 --sample-size 10 --alpha 1
```

The committed manifest under `manifests/` records the deterministic 400-example
extension used by the local 2,000-record distance study. It is metadata only;
the corresponding results and traces are not included.

## Clean 150-example baseline

The later baseline uses the same NQ sample manifest for all four methods and a
shared answer-format instruction. It keeps the model configuration fixed at
alpha `1.0`, greedy decoding, `bfloat16`, Qwen3 thinking disabled, and
`max_new_tokens=64` so short answers are less likely to be cut off. The saved
LLM judge is the same Qwen3-8B checkpoint used for generation and is therefore
not an independent evaluator.

The manifest is committed as metadata only. With the local dataset and model
available, a reproduction run is:

```bash
python clean_baseline_150.py \
  --input-file dataset/nq_dev_shard00_gold_context.tsv \
  --model-name /path/to/Qwen3-8B \
  --manifest manifests/clean_baseline_150_v2_sample_manifest.json \
  --output-dir outputs/clean_baseline_150_v2 \
  --sample-size 150 \
  --alpha 1 \
  --max-new-tokens 64 \
  --judge same_qwen3
```

The read-only first-divergence analysis is in
`analysis/clean_baseline_150_v2/`. The content analysis additionally records
descriptive B/C categories and the cases where MICD continues beyond the
Open-book answer; generated CSV tables and model traces remain local.

The independent Qwen3-14B-AWQ audit rejudges all 150 records before selecting
B/C cases. It does not reuse the earlier same-Qwen B/C subset; see
`analysis/next_phase_audit/judge_all150_qwen14.py` and the generated local
report when the judge model is available.
