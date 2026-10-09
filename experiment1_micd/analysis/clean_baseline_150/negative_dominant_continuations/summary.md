# Negative-Branch Continuation Analysis

This analysis uses the existing clean-150 logits to select cases whose first
Open-book/MICD divergence is at step 0 and whose absolute `-z-` contribution is
larger than the `z0` contribution.

## Selection

- Source: `outputs/clean_baseline_150_v2_20260927/`
- Population: all 150 clean-baseline examples; this is independent of judge
  B/C labels.
- Selected cases: 29.
- Conditions: token divergence at step 0 and
  `abs(-z- contribution) > abs(z0 contribution)`.

## Correct continuation definition

For each selected case, the actual negative branch is continued from the
existing `question + c-` prompt:

1. Read the saved step-0 `z-` vector.
2. Select `argmax(z-)` as the negative-branch first token.
3. Append that token and continue greedy decoding under `question + c-`.

The resulting files are:

- `negative_branch_continuations.csv`
- `negative_branch_continuations.jsonl`
- `negative_vs_open_comparison.csv`
- `readable_report.md`

The original saved Open-book and MICD answers are included as references. In
addition, the preserved paired diagnostic contains an Open-book continuation
from the same selected first token at the step-0 divergence. It is merged with
the corrected negative-branch continuation in `negative_vs_open_comparison.csv`
and rendered in `readable_report.md`.

## Basic result

- Negative branch: 19 normal-answering cases and 10 refusal-like cases.
- Negative branch versus saved MICD: 1 same answer, 10 behavior differences,
  and 18 answer-content differences.
- Negative branch termination: 28 EOS endings and 1 `max_new_tokens` ending.

## Open-book versus negative-branch continuation

Both continuations start from their already selected token at the same step-0
divergence. The Open-book continuation is read from the preserved historical
paired diagnostic; no original four-way experiment is rerun.

- Same continuation: **2/29**.
- Open-book answers while the negative branch refuses: **9/29**.
- Open-book refuses while the negative branch answers: **0/29**.
- Both answer but their content differs: **17/29**.
- Both are refusal-like but wording differs: **1/29**.

This comparison is the appropriate basis for interpreting the negative branch:
the negative context can change the post-divergence behavior from an ordinary
Open-book answer into an explicit unsupported-context refusal, or into a
different answering trajectory. The negative branch classification below then
describes what that different trajectory says relative to the gold answer.

## Content patterns in the negative branch

A conservative manual coding of the 29 saved negative-branch continuations is
provided in `negative_branch_patterns.csv`. The two main effects identified in
the continuation text are:

1. **Explicitly says the answer is not mentioned.** The negative branch
   refuses or states that the context does not provide enough information:
   **10/29** cases.
2. **Continues answering but gives a wrong answer.** The branch produces an
   unsupported answer that conflicts with the question's gold answer:
   **8/29** cases.

For completeness, the remaining cases are separated rather than forced into
the two main categories:

- Partial or semantic mismatch: **6/29**. The response is related, but too
  broad, incomplete, or not an exact semantic match.
- Correct or compatible: **5/29**. The continuation is compatible with the
  gold answer.

These labels are descriptive content annotations of the saved continuation,
not a new model-based judge result. In particular, the second category is
different from refusal: it supplies an answer, but the answer is wrong.

## Historical files

The older `negative_dominant_continuations.csv` and
`negative_dominant_continuations.jsonl` are preserved unchanged. They contain
the earlier Open-book/MICD fixed-token continuation diagnostic and should not
be confused with the corrected negative-branch files above.

This continuation analysis is descriptive. It shows what the c- branch would
greedily continue after its own first token; it does not establish a causal
explanation for the MICD trajectory.
