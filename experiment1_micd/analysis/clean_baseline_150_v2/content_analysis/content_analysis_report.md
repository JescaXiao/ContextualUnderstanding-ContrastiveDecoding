# Content Analysis: Clean Baseline v2

This is an offline analysis of the existing 150-example run. The operational primary label here is the saved LLM judge label; no model inference was run.
The judge is the same Qwen3-8B checkpoint used for generation, so it is not an independent evaluator.

## Overall results

| Method | N | EM correct | Judge correct | EOS | Length truncated |
|---|---:|---:|---:|---:|---:|
| closed_book | 150 | 12 | 59 | 145 | 5 |
| open_book | 150 | 59 | 123 | 139 | 11 |
| cad | 150 | 54 | 114 | 133 | 17 |
| micd | 150 | 50 | 125 | 142 | 8 |

## Open-book to MICD paired outcomes under judge

A (both correct): 117; B (Open correct, MICD wrong): 6; C (Open wrong, MICD correct): 8; D (both wrong): 19.

## Content-level B/C table

The labels below describe observed question/answer behavior. They are not claims about the hidden cause of the logits.

| Group | Example | Question | Question type | Content pattern | Observed result |
|---|---|---|---|---|---|
| B | `-2049551589682654986` | when was the latest version of chrome released | time-sensitive version/date | context-time conflict | Open follows the 2018 context; MICD substitutes a newer model-knowledge date/version. |
| B | `-2552145293528378476` | what kind of food did the woolly mammoth eat | diet/fact list | unsupported extra detail | MICD preserves the plant-food answer but appends an additional dung-fungus detail. |
| B | `-6017873780996025911` | what is the number of true positives (tp) | definition | overqualification | Both begin with the definition; MICD adds a caveat that the exact number depends on a dataset/model. |
| B | `7522947951683718709` | los angeles stadium at hollywood park opening date | opening date/year | redundant qualification | Both mention 2020; MICD adds a delayed-opening narrative, and the judge marks the longer wording wrong. |
| B | `837987629649092236` | when did one child policy end in china | historical date | date substitution | Open gives the gold 2016 date; MICD selects a different 2015 date. |
| B | `8445480979399089918` | where does the phrase rock chalk jayhawk come from | origin/source | long-answer continuation | Both produce long explanatory continuations; the paths diverge late and are vulnerable to length/continuation effects. |
| C | `-4846330438469216667` | what stations in seattle are owned by sinclair | entity/list | boilerplate-to-answer rescue | Open stops at a preamble; MICD emits a concrete station name, although the gold aliases contain two stations. |
| C | `-6140048837740392599` | south america became a collection of independent states between | historical time range | range refinement | MICD changes a broad early/mid-19th-century range to a narrower early-1820s/1830s range. |
| C | `-8153368396899020971` | when was harry potter and the philosopher's stone made | date with semantic ambiguity | made-versus-released disambiguation | Open gives filming dates; MICD includes the release date matching the gold alias, while also mentioning filming. |
| C | `1191475065742248285` | how much of the world's diamonds does de beers own | quantity/market-share distinction | qualification and disambiguation | MICD states the 33% rough-diamond market share and explicitly distinguishes it from ownership of all world diamonds. |
| C | `1321443496772706078` | when did indoor toilets become common in america | historical date | non-answer-to-direct-answer rescue | Open says the context does not mention the date; MICD provides the post-World-War-I answer. |
| C | `1735766792677422630` | who did the singing in into the woods | cast/attribution | concise paraphrase | MICD keeps the cast attribution while removing the longer recording-process explanation. |
| C | `741276805202122163` | who won the academy award for best original musical score | named entity/list | list compression | Open lists several names; MICD selects Alexandre Desplat, the gold person alias. |
| C | `8761534532663338953` | what is the role of the hse inspectorate | role/definition | focused paraphrase | MICD compresses the role into duties and includes investigation/research-related content. |

## What the B/C cases suggest

B cases are heterogeneous. Two are factual/date conflicts, one is an unsupported extra detail, one is an overqualified definition, one is a redundancy/answer-granularity case, and one is a long continuation where the answer is vulnerable to generation-length effects. Thus 'MICD harm' is not one content pattern in this sample.

C cases are also heterogeneous. They include refusal/boilerplate-to-answer rescues, temporal interpretation or precision changes, concise paraphrase rescues, and disambiguation of a quantity or named-entity answer. The common surface feature is that MICD changes the answer form or focus, but the content reason differs by question.

## MICD answer extensions

Using the saved answer strings, 10 of 150 MICD answers are strict whitespace-normalized prefix extensions of Open-book answers. Under case/punctuation-normalized core containment, 16 cases retain the Open-book answer while adding or wrapping content. These are descriptive answer-text observations, not assertions that the Open-book answer was complete or correct.

| Quantity | Count |
|---|---:|
| Strict whitespace-normalized prefix extension | 10 |
| Case/punctuation-normalized prefix extension | 13 |
| Core contained but not a prefix | 5 |
| All extension candidates including punctuation-only cases | 18 |
| Extension cases where Open is judge-correct | 17 |
| Extension cases where MICD is judge-correct | 16 |
| Open EOS and MICD not EOS | 0 |
| Both EOS | 18 |
| MICD length-truncated | 0 |

The full extension rows, including the first divergence step and saved-logit margins, are in `micd_extension_cases.csv`.

For the 10 strict prefix cases, the first divergence was Open-book EOS versus a non-EOS MICD token in all cases. At that step, the MICD-token minus Open-token margin in z+ was negative in 10/10 cases (mean -2.2000); the same margin in z- was negative in 9/10 cases (mean -7.3625); the final MICD margin was positive in 9/10 and tied in 1/10 (mean +3.2000). Both trajectories eventually ended in EOS for all 10 strict cases, and none of these MICD outputs hit the length cap.

## Interpreting the additions

1. The prompt asks for a concise final answer, but it also says to include all necessary information. For definition, list, date, and attribution questions, the model can interpret a complete explanatory clause as part of the final answer. The instruction therefore reduces reasoning-style output but does not impose a hard one-span answer format.
2. MICD does not append text through a separate post-processing step. At the first divergence, it selects a different token using the combined score `z_MICD = z0 + z+ - z-`; later tokens are generated autoregressively from that new prefix. A small early change can therefore lead to a longer explanatory continuation.
3. In the strict prefix cases, the Open-book path selects EOS while MICD selects a non-EOS continuation. The relevant quantity is the final score margin between those two tokens: `[z0(m)-z0(e)] + [z+(m)-z+(e)] - [z-(m)-z-(e)]`. A positive value means the continuation token beats EOS under MICD at that step. It does not mean that z+ alone preferred the continuation.
4. The observed extensions include both helpful and harmful cases, and some occur with both paths eventually ending in EOS. Therefore the phenomenon is not reducible to EOS truncation alone; it is partly a consequence of the token-level stopping/continuation decision and partly the model's interpretation of what counts as a concise complete answer.

## Limits

The judge is not independent, the B/C sample counts are small, and the qualitative content labels are descriptive. The current data do not establish that a specific content feature causes MICD to rescue or harm an answer. A separate human or independent judge evaluation would be needed to distinguish true semantic changes from evaluator sensitivity to answer format.
