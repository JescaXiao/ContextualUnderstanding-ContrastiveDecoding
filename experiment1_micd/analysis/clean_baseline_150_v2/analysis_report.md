# Clean 150 v2: unified short-answer prompt

This is an offline analysis of the new run using the exact shared prompt requested for all four methods.
The sample manifest is reused from the previous 150-example run; no previous output is overwritten.

## Paired Open-book -> MICD outcomes

| Evaluation | A: both correct | B: Open correct / MICD wrong | C: Open wrong / MICD correct | D: both wrong |
|---|---:|---:|---:|---:|
| EM | 48 | 11 | 2 | 89 |
| LLM judge | 117 | 6 | 8 | 19 |

## Method totals

| Method | N | EM correct | LLM judge correct | Judge parsed | Mean F1 | Truncated |
|---|---:|---:|---:|---:|---:|---:|
| closed_book | 150 | 12 | 59 | 150 | 0.2389 | 5 |
| open_book | 150 | 59 | 123 | 150 | 0.6321 | 11 |
| cad | 150 | 54 | 114 | 150 | 0.5948 | 17 |
| micd | 150 | 50 | 125 | 150 | 0.5919 | 8 |

## First-divergence margin summaries

The following margins are calculated only for B/C cases with a token-level first divergence. `m` is the MICD-selected token and `o` is the Open-book-selected token.

| Evaluation | Group | Margin | N | Mean | Median | SD | Positive fraction |
|---|---|---|---:|---:|---:|---:|---:|
| em | B | z0_m_minus_o | 11 | -0.9943181818181818 | -2.875 | 5.494473886108111 | 0.36363636363636365 |
| em | B | zp_m_minus_o | 11 | -3.5454545454545454 | -3.25 | 2.423999751111462 | 0.0 |
| em | B | zm_m_minus_o | 11 | -7.642045454545454 | -10.0 | 6.1621145295431345 | 0.18181818181818182 |
| em | B | micd_m_minus_o | 11 | 3.102272727272727 | 2.5 | 2.6791324186252767 | 0.9090909090909091 |
| em | C | z0_m_minus_o | 2 | -6.15625 | -6.15625 | 12.65625 | 0.5 |
| em | C | zp_m_minus_o | 2 | -2.0 | -2.0 | 0.5 | 0.0 |
| em | C | zm_m_minus_o | 2 | -15.03125 | -15.03125 | 8.65625 | 0.0 |
| em | C | micd_m_minus_o | 2 | 6.875 | 6.875 | 4.5 | 1.0 |
| judge | B | z0_m_minus_o | 6 | 6.395833333333333 | 3.1875 | 18.104789977762483 | 0.6666666666666666 |
| judge | B | zp_m_minus_o | 6 | -3.4375 | -2.75 | 3.1488671904882453 | 0.0 |
| judge | B | zm_m_minus_o | 6 | -7.036458333333333 | -11.484375 | 23.12196219254933 | 0.3333333333333333 |
| judge | B | micd_m_minus_o | 6 | 9.994791666666666 | 11.171875 | 7.612276283544489 | 1.0 |
| judge | C | z0_m_minus_o | 8 | -0.8984375 | -3.5625 | 9.774705153601502 | 0.25 |
| judge | C | zp_m_minus_o | 8 | -6.109375 | -4.375 | 5.136206307614113 | 0.0 |
| judge | C | zm_m_minus_o | 8 | -15.453125 | -12.0625 | 10.909461830075534 | 0.0 |
| judge | C | micd_m_minus_o | 8 | 8.4453125 | 6.875 | 7.205509874991065 | 1.0 |

## Margin definition

For each B/C case, margins are measured at the first free-running token divergence, where both methods have the same prior generated prefix:

- `z0(m)-z0(o)`: question-only raw-logit margin between the MICD token m and Open-book token o.
- `z+(m)-z+(o)`: relevant-context raw-logit margin.
- `z-(m)-z-(o)`: irrelevant-context raw-logit margin.
- `MICD(m)-MICD(o)`: `(z0 + z+ - z-)(m) - (z0 + z+ - z-)(o)`; positive means MICD selects m over o.

The LLM judge is the same Qwen3-8B checkpoint used for generation and is therefore not an independent evaluator. EM and judge classifications are reported separately; disagreements should be manually audited rather than treated as ground truth.

The margin tables describe token-selection associations at the first divergence. They do not establish a causal mechanism.
