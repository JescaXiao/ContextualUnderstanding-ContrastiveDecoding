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

## Main entry points

- `prepare_nq.py`: convert original NQ JSONL or NQ Parquet into the TSV input.
- `run.py`: run Closed-book, Open-book, CAD, and MICD.
- `stage2_cminus.py`: run MICD with Random, Fixed, Fixed + Permutation, or Most Distant `c-`.
- `single_example.py`: readable single-question token-level analysis.
- `test_model.py`: local model/device smoke check.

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
