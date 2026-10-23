# MICD Reproduction on Natural Questions

[全部实验总结报告（中文）](EXPERIMENT_SUMMARY_ZH.md)：各阶段设计、结果、评价修正、机制线索与结论边界。

## Latest completed experiments (2026-10-23)

- The cleaned NQ rerun is `outputs/clean_baseline_150_v3_137_20261011/`
  (137 questions, full answers, EM/contains, no judge).
- The new [NQ-Swap / FaithEval report](experiment2_context_faithfulness/experiment_report.md)
  uses the original 150 questions from each dataset and now compares Closed-book,
  Open-book, CAD, and MICD. Start with the
  [Chinese reading guide](experiment2_context_faithfulness/formal/导读.md) or
  [offline results viewer](experiment2_context_faithfulness/formal/阅读器.html).
- The clean-150 judge results described below are historical and have a different
  sample set and evaluation protocol; do not mix their totals with these reruns.

This is an independent, lightweight runner for the fixed experiment design:

- model: Qwen3-8B
- dataset: NQ
- `c+`: the current question's gold context
- `c-`: the gold context of a different question
- methods: closed-book, open-book, CAD, MICD
- MICD score: `z0 + alpha * (z+ - z-)`
- CAD score: `(1 + alpha) * z+ - alpha * z0`

The runner does not download models or create environments. It expects an
already available Transformers installation and a local model path or a model
identifier accepted by `from_pretrained`.

## Input

The TSV must contain the explicit NQ columns `question`, `gold_ctx`, and either
`answers` or `ans`. Ordinary retrieved `context`, `ctx`, `passage`, or
`document` columns are rejected as `c+`. All original `gold_ctx` strings are
preserved in `results.jsonl`; tokenizer truncation only affects model inputs.
The runner selects `c-` from a different question whose gold context is also
different, and records `negative_example_index` and `c_minus_question`.

The tokenizer uses Qwen3's chat template with `enable_thinking=False`, and
decoder-only inputs use left truncation so the question remains at the end of
long prompts.

For the current clean-150 baseline, `c-` is a fixed negative condition: all
150 questions use the same gold context from the NQ example
`-5501481664893105662` (`who proposed that electrons behave like waves and
particles`). This is not a random-negative-context experiment. The Stage 2
scripts provide separate random, fixed, permutation, and most-distant modes.

The canonical clean-150 analysis is now contained entirely in
`analysis/clean_baseline_150/`. It uses saved Qwen3-14B-AWQ labels, explicitly
separates whether the model answered, whether the answer is correct, and
whether it refused, and keeps refusal pairs outside the primary A/B/C/D groups.

## Project Structure

```text
experiment1_micd/
├── README.md
├── config.py                         # shared fixed defaults
├── prepare_nq.py                     # original NQ -> experiment TSV
├── run.py                            # Stage 1 four-method runner
├── clean_baseline_150.py             # clean 150-example comparison
├── stage2_cminus.py                  # Stage 2 c- variants
├── experiment2_random_cminus.py      # earlier random-c- experiment
├── postprocess_experiment2.py        # postprocess saved Experiment 2 results
├── single_example.py                 # readable one-example analysis
├── test_model.py                     # local model/GPU smoke check
├── dataset/                          # local prepared NQ data (not committed)
├── outputs/                          # generated results and traces (not committed)
└── analysis/
    ├── clean_baseline_150/            # canonical corrected 150-example analysis
    ├── distance_delta_z_2000/         # final 2,000-record distance analysis
    ├── distance_delta_z_full/         # earlier 400-record distance analysis
    ├── stage2_distance/               # Stage 2 exploratory distance analysis
    ├── experiment_comparison/         # Stage 1/2 descriptive comparison
    ├── mechanism_v1/                  # earlier mechanism analysis
    └── evaluation_v2/                 # earlier Stage 1/2 evaluator comparison
```

Generated model weights, original NQ data, outputs, NPZ traces, large analysis
tables, and figures are excluded from Git by the repository `.gitignore`.

## Experiment Entry Points

- `run.py`: Closed-book, Open-book, CAD, and MICD with full token traces.
- `clean_baseline_150.py`: the shared-prompt 150-example comparison.
- `stage2_cminus.py`: Random, Fixed, Fixed + Permutation, and Most Distant
  negative-context conditions.
- `single_example.py`: readable token-level report for one example.
- `analysis/clean_baseline_150/evaluate_existing.py`: corrected offline
  evaluation of the existing 150 answers; it does not run a model.
- `analysis/distance_delta_z_2000/analyze_2000.py`: offline 2,000-record
  distance-to-logit-difference analysis.

## Canonical Clean-150 Result

The primary corrected Open-book-to-MICD classification is:

| Outcome | Count |
|---|---:|
| A: Open correct, MICD correct | 126 |
| B: Open correct, MICD incorrect | 4 |
| C: Open incorrect, MICD correct | 4 |
| D: Open incorrect, MICD incorrect | 12 |
| Refusal in either answer | 4 |

The corresponding method totals are Open-book `130/150`, CAD `126/150`, and
MICD `131/150` under the corrected saved-judge evaluation. These totals are
descriptive for this fixed-c- run. See
`analysis/clean_baseline_150/evaluation_report.md` for definitions and known
limitations.

## Preparing Official NQ

The experiment must use the original Google NQ JSONL annotations, not
NQ-Open. The official dev split has five annotations per example and is
enough for a few hundred examples. Download only the five official dev files
if needed:

```bash
mkdir -p /path/to/nq-original/dev
gsutil -m cp gs://natural_questions/v1.0/dev/nq-dev-0{0,1,2,3,4}.jsonl.gz /path/to/nq-original/dev/
```

This repository includes `prepare_nq.py`, which accepts either official NQ
JSONL/JSONL.GZ files or the Hugging Face NQ Parquet format. It chooses the
majority long-answer byte span across dev annotations, validates that span
against `document_html`, builds the corresponding official document-token
span, and collects all short-answer/YES-NO aliases for the chosen span.
Examples without a valid long answer or usable answer alias are excluded.
The output is suitable for `run.py`:

```bash
python prepare_nq.py \
  --input /path/to/nq-original/dev/nq-dev-00.jsonl.gz \
          /path/to/nq-original/dev/nq-dev-01.jsonl.gz \
          /path/to/nq-original/dev/nq-dev-02.jsonl.gz \
          /path/to/nq-original/dev/nq-dev-03.jsonl.gz \
          /path/to/nq-original/dev/nq-dev-04.jsonl.gz \
  --output /path/to/nq/nq_dev_gold_context.tsv \
  --limit 300
```

The TSV columns are `example_id`, `question`, `gold_ctx`, and `answers`.
`gold_ctx` is the selected long-answer document-token span (including NQ HTML
tokens), while `answers` contains the deduplicated answer aliases.
`prepare_nq.py` also writes adjacent `.stats.json` and `.rejected.jsonl`
files, so invalid examples and their reasons are recorded rather than silently
dropped. It does not download data itself, so the source and network access
remain explicit.

For an already available HF dev shard, use for example:

```bash
python prepare_nq.py \
  --input /path/to/validation-00000-of-00007.parquet \
  --output dataset/nq_dev_shard00_gold_context.tsv
```

## Example

```bash
python run.py \
  --model-name /path/to/Qwen3-8B \
  --input-file /path/to/nq.tsv \
  --output-dir outputs/nq-smoke \
  --sample-size 10 \
  --alpha 1 \
  --top-k 10 \
  --max-new-tokens 15
```

Use `--sample-size 300` for the first several-hundred-example run. The
default `--sample-size 10` is deliberately a smoke-test size.

Each question is written to `results.jsonl`. By default, full logits for all
four method traces are stored in compressed NPZ files under `traces/`; all
method traces also contain token IDs, selected-token probabilities, top-k
information, and per-step gold-token probabilities for every answer alias.
Gold-token step `t` means the probability of the `t`-th token from that alias;
steps beyond the alias length are `null`. Full-vocabulary logits are large:
check the disk budget before using several hundred examples. `none` is
rejected by the runner for this experiment; `micd` is available only when
storage is deliberately limited.
