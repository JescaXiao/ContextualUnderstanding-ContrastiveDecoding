# Clean-150 first-divergence record after independent rejudgment

This record was generated from existing clean-150 answers and saved NPZ traces. It does not rerun Qwen3-8B generation and does not modify source results.

## Evaluation basis

- Independent judge: `/mnt/data/xiaowenxi/models/Qwen3-14B-AWQ`
- All 150 records were judged for Closed-book, Open-book, CAD, and MICD.
- B/C are selected from the new Qwen3-14B labels: B = Open-book CORRECT and MICD not CORRECT; C = Open-book not CORRECT and MICD CORRECT.
- REFUSAL is retained as a separate judge label and is not counted as correct for paired grouping.
- Current clean-150 c- is fixed: NQ example `-5501481664893105662`, question `who proposed that electrons behave like waves and particles`.

## New groups

- A = `126`, B = `5`, C = `7`, D = `12`.
- B/C total = `12`; B/C step 0 = `8` (66.7% if nonzero); later token step = `4`; length-only/no token divergence = `0`.

## First-divergence distribution

- All 150: step 0 = `40` (26.7%); later token divergence = `33`; length-only/no token divergence = `77`.
- In the new B/C subset, the larger absolute added term is z0 in `4`, -z- in `8`, and tied in `0`.

At alpha=1, the first shared-prefix divergence decomposes as:

```text
MICD margin(m,o) = [z+(m)-z+(o)] + [z0(m)-z0(o)] + [-z-(m)+z-(o)]
```

The contribution counts are descriptive comparisons at the first divergence, not causal claims.

## New B/C cases

| Group | Example ID | Step | Dominant term | Question |
|---|---|---:|---|---|
| B | `4353796127200895834` | 1 | -z- | how long is a whale shark in meters |
| C | `-4846330438469216667` | 0 | z0 | what stations in seattle are owned by sinclair |
| C | `-1003552412210538439` | 3 | -z- | who has the most all ireland hurling medals |
| C | `-6140048837740392599` | 4 | -z- | south america became a collection of independent states between |
| B | `-2049551589682654986` | 0 | -z- | when was the latest version of chrome released |
| C | `-551363795407275714` | 0 | z0 | who is pictured on the 5000 dollar bill |
| B | `1533485886147206292` | 0 | -z- | who did the minnesota vikings lose to in the super bowl |
| B | `-1518558568399916314` | 0 | z0 | do you need a gun license in pennsylvania |
| C | `1321443496772706078` | 0 | -z- | when did indoor toilets become common in america |
| B | `837987629649092236` | 0 | -z- | when did one child policy end in china |
| C | `-8153368396899020971` | 0 | -z- | when was harry potter and the philosopher's stone made |
| C | `741276805202122163` | 4 | z0 | who won the academy award for best original musical score |
