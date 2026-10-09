# Clean-150 Analysis

This directory is the single canonical analysis for the completed clean-150
experiment in `outputs/clean_baseline_150_v2_20260927/`. Older clean-150
reports used either the generation model as judge or an earlier Qwen3-14B
classification that did not separate answer status, correctness, and refusal.
Those reports are not part of the current project tree.

## Experimental condition

- 150 fixed NQ examples from the committed sample manifest.
- Qwen3-8B generation with a shared concise-answer prompt.
- Closed-book, Open-book, CAD, and MICD use the same model and decoding setup.
- Alpha is `1.0` and decoding is greedy.
- All examples use the same fixed `c-`: NQ example
  `-5501481664893105662`, whose question is
  `who proposed that electrons behave like waves and particles`.
- Qwen3-14B-AWQ supplied the saved independent raw labels. The current
  evaluation applies explicit, auditable guards without rerunning either
  generation model or judge.

## Current evaluation

`per_example_judged.csv` is the primary table. For each example and method it
stores separate fields for:

- `answered`: whether the output attempts an answer rather than refusing or
  ending at an incomplete answer prefix;
- `answer_correct`: corrected correctness based on the saved Qwen3-14B label
  and the documented conservative guards;
- `final_class`: `CORRECT`, `INCORRECT`, or `REFUSAL`;
- `context_supported`: a lexical proxy indicating whether a normalized gold
  alias appears in `c+` as a token sequence.

`context_supported` is not a semantic LLM judgment. The original independent
judge output did not save that decision, so `context_support_semantic` is
explicitly unavailable.

The primary Open-book-to-MICD paired result excludes refusal pairs from A/B/C/D:

| Group | Count |
|---|---:|
| A: both correct | 126 |
| B: Open correct, MICD incorrect | 4 |
| C: Open incorrect, MICD correct | 4 |
| D: both incorrect | 12 |
| Refusal in pair | 4 |

## Reports kept in the repository

- `evaluation_report.md`: definitions, totals, corrected judge errors, and
  paired outcomes.
- `evaluation_summary.json`: machine-readable summary.
- `b_c_readable.md`: readable token-level report for the eight non-refusal
  Open-book/MICD B/C cases.
- `first_divergence_summary.md`: first-token divergence and `z0` versus `-z-`
  contribution summary.
- `negative_dominant_continuations/summary.md`: boundary note for the preserved
  historical continuation artifact.
- `negative_dominant_continuations/readable_report.md`: case-by-case readable
  rendering of all 29 true c- / z- branch continuations.

## Local generated tables

The following files exist in the research workspace but are ignored by Git:

- `per_example_judged.csv`: all 150 examples x 4 methods;
- `paired_outcomes_micd.csv` and `paired_outcomes_cad.csv`: paired outcomes,
  with refusals separated by `paired_group`;
- `classification_corrections.csv`: the four saved Qwen3-14B `CORRECT` labels
  rejected by transparent quality guards;
- `first_divergence_bc.csv`: token-level decomposition for current B/C cases;
- `qwen14_judge_all150.jsonl`: immutable raw Qwen3-14B-AWQ judge output used by
  the corrected offline evaluator.

`make_continuation_report.py` regenerates the readable report from the saved
negative-branch JSONL only; it does not run a model.

## Scripts

- `evaluate_existing.py`: regenerate the current evaluation and B/C reports
  from saved answers, raw judge labels, and NPZ traces. It does not run model
  generation or judging.
- `first_divergence.py`: shared trace/decomposition helpers.
- `judge_helpers.py` and `judge_all150_qwen14.py`: the independent judge
  implementation retained for reproducibility. Running `judge_all150_qwen14.py`
  does invoke the judge model; it is not needed to reproduce the current
  corrected tables from the saved raw labels.
- `continue_negative_dominant.py`: follow-up continuation script retained for
  reproducibility.

## Historical continuation artifact

`negative_dominant_continuations/` is preserved unchanged because its generated
answers may be useful later. Its 29-case selection predates the corrected
evaluation and is not the current B/C set. Do not use its category counts as
the canonical clean-150 correctness result.

To rebuild only the corrected offline analysis:

```bash
conda run -n research python analysis/clean_baseline_150/evaluate_existing.py
```
