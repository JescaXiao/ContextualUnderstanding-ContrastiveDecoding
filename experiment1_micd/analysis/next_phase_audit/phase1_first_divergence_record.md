# Phase 1 first-divergence experiment record

This is a new offline record generated from the existing clean-150 run. No Qwen3-8B answers were regenerated and no source result was changed.

## Frozen condition

- Dataset: NQ; model generation: Qwen3-8B.
- c+: current question's gold context.
- c-: fixed across the clean-150 run, specifically the gold context for negative example `-5501481664893105662` (question: `who proposed that electrons behave like waves and particles`).
- alpha: 1.0; MICD: `z0 + z+ - z-`.
- Source: `outputs/clean_baseline_150_v2_20260927/results.jsonl` and its saved NPZ traces.

## Where the first divergence falls

- All 150: step 0 = `40` (26.7%); later token divergence = `33`; length-only/no token divergence = `77`.
- Frozen same-Qwen B/C cases (14): step 0 = `9` (64.3%); later token divergence = `5`; length-only/no token divergence = `0`.

## alpha=1 contribution decomposition

For Open-book token `o` and MICD token `m` at a shared-prefix first divergence:

```text
MICD margin(m,o) = [z+(m)-z+(o)]
                  + [z0(m)-z0(o)]
                  + [-z-(m)+z-(o)]
```

Among the 14 B/C cases with token-level divergence, the larger absolute added term is z0 in `5`, -z- in `9`, and tied in `0`.

A case list with step, selected tokens, raw scores, and the two contribution terms is in `first_divergence_contribution_14.csv`. The readable answer/context/judge report is in `b_c_readable_qwen14.md`.

## Affected questions

| Group | Example ID | Step | Dominant term | Question |
|---|---|---:|---|---|
| C | `-4846330438469216667` | 0 | z0 | what stations in seattle are owned by sinclair |
| C | `-6140048837740392599` | 4 | -z- | south america became a collection of independent states between |
| C | `1735766792677422630` | 8 | -z- | who did the singing in into the woods |
| B | `-2049551589682654986` | 0 | -z- | when was the latest version of chrome released |
| B | `-6017873780996025911` | 0 | -z- | what is the number of true positives (tp) |
| C | `1321443496772706078` | 0 | -z- | when did indoor toilets become common in america |
| B | `837987629649092236` | 0 | -z- | when did one child policy end in china |
| C | `-8153368396899020971` | 0 | -z- | when was harry potter and the philosopher's stone made |
| B | `7522947951683718709` | 0 | z0 | los angeles stadium at hollywood park opening date |
| C | `1191475065742248285` | 0 | -z- | how much of the world's diamonds does de beers own |
| B | `-2552145293528378476` | 35 | z0 | what kind of food did the woolly mammoth eat |
| C | `741276805202122163` | 4 | z0 | who won the academy award for best original musical score |
| C | `8761534532663338953` | 0 | -z- | what is the role of the hse inspectorate |
| B | `8445480979399089918` | 29 | z0 | where does the phrase rock chalk jayhawk come from |