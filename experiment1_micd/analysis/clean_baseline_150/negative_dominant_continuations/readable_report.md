# Negative-Branch Continuation Analysis

This report uses the saved c- / z- branch continuations. It does not rerun the original clean-150 experiment and does not modify the original results or traces.

## What was continued

For each selected case, the report continues only the negative branch:

1. Use the existing `question + c-` prompt.
2. Take `argmax(z-)` at the saved first-divergence step as the negative-branch first token.
3. Append that token and continue ordinary greedy decoding under `question + c-`.

The Open-book and MICD texts shown below are the original saved answers for comparison. They are not newly generated continuations in this report.

## Selection criterion

The 29 cases come from all 150 clean-baseline examples and satisfy:

- Open-book and MICD first differ at step 0;
- the difference is a token divergence;
- `abs(-z- contribution) > abs(z0 contribution)` for the Open/MICD candidate-token pair.

At alpha=1:

```text
MICD(m) - MICD(o)
= [z+(m)-z+(o)] + [z0(m)-z0(o)] + [-z-(m)+z-(o)]
```

Selected cases: **29**

## Aggregate summary

| Quantity | Count |
|---|---:|
| Negative branch normal answering | 19 |
| Negative branch refusal-like | 10 |
| Open-book continuation normal answering | 28 |
| Open-book continuation refusal-like | 1 |
| Negative branch same as saved MICD | 1 |
| Negative/MICD behavior difference | 10 |
| Negative/MICD answer content difference | 18 |

### Open-book versus negative-branch continuation

Both texts below start from the already selected token at the same step-0 divergence. The Open-book continuation comes from the preserved historical paired diagnostic; the negative continuation comes from the corrected `z-` branch diagnostic.

| Comparison | Count |
|---|---:|
| Same continuation | 2 |
| Open-book answers, negative branch refuses | 9 |
| Open-book refuses, negative branch answers | 0 |
| Both answer, content differs | 17 |
| Both refuse, wording differs | 1 |

## Content patterns in the negative branch

The following is a conservative manual content coding of the saved negative-branch continuation. It is descriptive, not a new model-based evaluation.

| Pattern | Count | Interpretation |
|---|---:|---|
| `context_not_found` | 10 | The branch explicitly says the context does not mention or provide the answer. |
| `unsupported_wrong_answer` | 8 | The branch continues answering but gives a clearly wrong or conflicting answer. |
| `partial_or_semantic_mismatch` | 6 | The branch is related, but incomplete, too broad, or not an exact semantic match. |
| `correct_or_compatible` | 5 | The branch is compatible with the gold answer. |

The two main negative-branch effects are therefore: (1) explicitly declining because the answer is not found in the negative context, and (2) continuing with an unsupported or incorrect answer. The latter is not the same as a refusal: it supplies content, but the content conflicts with the question's gold answer.

## Case-by-case analysis

### 1. -2796541333611735730

**Question:** when's the last time army won the army navy game

**Gold answers:** ["2017", "Army"]
**Negative-branch pattern:** `context_not_found` — explicitly says the context does not provide the answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `Army` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 42.5 |
| z- score on Open-book token | 42.5 |
| z- score on MICD token | 11.6875 |

#### Original saved answers

**Open-book:**

> The last time Army won the Army-Navy Game was in **1993**.

**MICD:**

> Army last won the Army-Navy Game on **December 15, 1973**.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The last time Army won the Army-Navy Game was in **1993**.
>
> In that game, Army defeated Navy **44-43** at **Giants Stadium** in **East Rutherford, New Jersey**.

Behavior: **normal_answering**; termination: **eos**; length: **51 tokens**.

#### Negative-branch continuation

Behavior: **refusal_like**; content pattern: **context_not_found**; termination: **eos**; length: **21 tokens**.

> The provided context does not contain information about the last time the Army won the Army-Navy game.

Comparison: **open_answer_negative_refusal**.

Comparison with saved MICD: **behavior_difference**.

---

### 2. 1420146296895908944

**Question:** where did the battle of issus take place

**Gold answers:** ["in southern Anatolia", "southern Anatolia"]
**Negative-branch pattern:** `partial_or_semantic_mismatch` — gives a related location but not the gold location precisely
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `s` |
| MICD first token | `south` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 43.25 |
| z- score on Open-book token | 12.375 |
| z- score on MICD token | 9.125 |

#### Original saved answers

**Open-book:**

> southern Anatolia, near the mouth of the Pinarus River and the town of Issus

**MICD:**

> southern Anatolia, near the mouth of the Pinarus River and the town of Issus

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> southern Anatolia, near the mouth of the Pinarus River and the town of Issus

Behavior: **normal_answering**; termination: **eos**; length: **22 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **partial_or_semantic_mismatch**; termination: **eos**; length: **30 tokens**.

> The battle of Issus took place near the city of Issus, located on the coast of the Aegean Sea in modern-day Turkey.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 3. -2385757550383917711

**Question:** in the song i drive your truck who is he talking about

**Gold answers:** ["his brother", "his brother, who died in action in the United States Army"]
**Negative-branch pattern:** `unsupported_wrong_answer` — answers deceased father instead of the brother
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `the` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 44.0 |
| z- score on Open-book token | 44.0 |
| z- score on MICD token | 31.75 |

#### Original saved answers

**Open-book:**

> The narrator is talking about his brother who died in the United States Army.

**MICD:**

> the narrator's brother who died in the United States Army

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The narrator is talking about his brother who died in the United States Army.

Behavior: **normal_answering**; termination: **eos**; length: **16 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **unsupported_wrong_answer**; termination: **eos**; length: **25 tokens**.

> The song "I Drive Your Truck" by Jason Isbell is about a man who is talking about his deceased father.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 4. -7193659225192419458

**Question:** what is the collection of the districts to the east of the jordan river

**Gold answers:** ["Golan Heights", "Jordan"]
**Negative-branch pattern:** `unsupported_wrong_answer` — answers Transjordan instead of the gold Golan Heights/Jordan
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `G` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 38.5 |
| z- score on Open-book token | 38.5 |
| z- score on MICD token | 29.75 |

#### Original saved answers

**Open-book:**

> The Golan Heights and Jordan.

**MICD:**

> Golan Heights and Jordan

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The Golan Heights and Jordan.

Behavior: **normal_answering**; termination: **eos**; length: **8 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **unsupported_wrong_answer**; termination: **eos**; length: **21 tokens**.

> The collection of the districts to the east of the Jordan River is known as the Transjordan.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 5. 4145408349385326530

**Question:** where does the last name galvez come from

**Gold answers:** ["Spanish", "Spanish surname"]
**Negative-branch pattern:** `context_not_found` — explicitly says the context does not mention the answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `Spanish` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 50.25 |
| z- score on Open-book token | 50.25 |
| z- score on MICD token | 15.9375 |

#### Original saved answers

**Open-book:**

> The last name Galvez comes from Spain.

**MICD:**

> Spanish origin.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The last name Galvez comes from Spain.

Behavior: **normal_answering**; termination: **eos**; length: **10 tokens**.

#### Negative-branch continuation

Behavior: **refusal_like**; content pattern: **context_not_found**; termination: **eos**; length: **29 tokens**.

> The context provided does not mention the last name Galvez. Therefore, no information is available to determine its origin based on the given text.

Comparison: **open_answer_negative_refusal**.

Comparison with saved MICD: **behavior_difference**.

---

### 6. 4258774345472766325

**Question:** when was the last time lebron scored 50 points

**Gold answers:** ["March 5, 2008", "November 3, 2017"]
**Negative-branch pattern:** `context_not_found` — explicitly says the context does not contain the answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `Le` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 43.25 |
| z- score on Open-book token | 43.25 |
| z- score on MICD token | 30.25 |

#### Original saved answers

**Open-book:**

> The last time LeBron James scored 50 points was on **November 3, 2017**, in a game against the Washington Wizards. He scored **57 points** in that game, which was also his second-highest scoring game of his career.

**MICD:**

> LeBron James last scored 50 points on **November 3, 2017**, in a game against the Washington Wizards.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The last time LeBron James scored 50 points was on **November 3, 2017**, in a game against the Washington Wizards. He scored **57 points** in that game, which was also his second-highest scoring game of his career.

Behavior: **normal_answering**; termination: **eos**; length: **56 tokens**.

#### Negative-branch continuation

Behavior: **refusal_like**; content pattern: **context_not_found**; termination: **eos**; length: **14 tokens**.

> The context provided does not contain information about LeBron's scoring history.

Comparison: **open_answer_negative_refusal**.

Comparison with saved MICD: **behavior_difference**.

---

### 7. 6447777231012695504

**Question:** who was the 11th prime minister of canada

**Gold answers:** ["Arthur Meighen", "R. B. Bennett"]
**Negative-branch pattern:** `context_not_found` — explicitly says the context does not mention the answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `Based` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 32.75 |
| z- score on Open-book token | 32.75 |
| z- score on MICD token | 12.625 |

#### Original saved answers

**Open-book:**

> The 11th Prime Minister of Canada was **John Abbott**. He served from **April 21, 1896, to April 21, 1896**, which was a very short tenure, lasting just one day. He was the first and only Prime Minister to serve

**MICD:**

> Based on the list of Canadian Prime Ministers in the provided table, the **11th Prime Minister of Canada** was **Louis St. Laurent**. His tenure was from **April 11, 1948, to June 21, 1957**.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The 11th Prime Minister of Canada was **John Abbott**. He served from **April 21, 1896, to April 21, 1896**, which was a very short tenure, lasting just one day. He was the first and only Prime Minister to serve

Behavior: **normal_answering**; termination: **max_new_tokens**; length: **64 tokens**.

#### Negative-branch continuation

Behavior: **refusal_like**; content pattern: **context_not_found**; termination: **eos**; length: **17 tokens**.

> The provided context does not mention the 11th prime minister of Canada.

Comparison: **open_answer_negative_refusal**.

Comparison with saved MICD: **behavior_difference**.

---

### 8. -2049551589682654986

**Question:** when was the latest version of chrome released

**Gold answers:** ["2018-01-22", "2018-01-23 (Android)\n2018-01-24 (iOS)\n2018-01-24\n("]
**Negative-branch pattern:** `unsupported_wrong_answer` — gives a 2023 date while the gold aliases are 2018 dates
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `As` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 45.0 |
| z- score on Open-book token | 45.0 |
| z- score on MICD token | 22.875 |

#### Original saved answers

**Open-book:**

> The latest version of Chrome, as of the information provided, is **Chrome 66.0**, which was released on **2018-01-22** for **Windows, macOS, and Android**. This version is noted as the **Current Canary channel** version.

**MICD:**

> As of May 2025, the latest version of Google Chrome is **124.0.6331.125**, which was released on **April 2, 2025**.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The latest version of Chrome, as of the information provided, is **Chrome 66.0**, which was released on **2018-01-22** for **Windows, macOS, and Android**. This version is noted as the **Current Canary channel** version.

Behavior: **normal_answering**; termination: **eos**; length: **61 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **unsupported_wrong_answer**; termination: **eos**; length: **19 tokens**.

> The latest version of Chrome was released on October 2, 2023.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 9. 8594030243394572667

**Question:** how many senators are there in the us senate

**Gold answers:** ["100", "100 members", "100 members, two from each of the 50 states"]
**Negative-branch pattern:** `correct_or_compatible` — gives the gold number 100
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `1` |
| MICD first token | `There` |
| Negative branch first token: argmax(z-) | `1` (id 16) |
| z- score on negative first token | 40.25 |
| z- score on Open-book token | 40.25 |
| z- score on MICD token | 35.5 |

#### Original saved answers

**Open-book:**

> 100

**MICD:**

> There are 100 senators in the US Senate.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> 100

Behavior: **normal_answering**; termination: **eos**; length: **4 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **correct_or_compatible**; termination: **eos**; length: **4 tokens**.

> 100

Comparison: **same_continuation**.

Comparison with saved MICD: **answer_content_difference**.

---

### 10. 1533485886147206292

**Question:** who did the minnesota vikings lose to in the super bowl

**Gold answers:** ["Kansas City Chiefs", "Miami Dolphins", "Oakland Raiders", "Pittsburgh Steelers"]
**Negative-branch pattern:** `unsupported_wrong_answer` — gives the 49ers, absent from the gold answer set
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `New` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 41.25 |
| z- score on Open-book token | 41.25 |
| z- score on MICD token | 18.0 |

#### Original saved answers

**Open-book:**

> The Minnesota Vikings did not lose to any team in the Super Bowl. The Minnesota Vikings have never won a Super Bowl, and they have not appeared in the Super Bowl since their last appearance in Super Bowl XI in 1977, where they lost to the Oakland Raiders.

**MICD:**

> New England Patriots

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The Minnesota Vikings did not lose to any team in the Super Bowl. The Minnesota Vikings have never won a Super Bowl, and they have not appeared in the Super Bowl since their last appearance in Super Bowl XI in 1977, where they lost to the Oakland Raiders.

Behavior: **normal_answering**; termination: **eos**; length: **57 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **unsupported_wrong_answer**; termination: **eos**; length: **18 tokens**.

> The Minnesota Vikings lost to the San Francisco 49ers in Super Bowl LV.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 11. -6017873780996025911

**Question:** what is the number of true positives (tp)

**Gold answers:** ["measures the proportion of positives that are correctly identified as such", "the proportion of positives that are correctly identified as such"]
**Negative-branch pattern:** `unsupported_wrong_answer` — gives 0 instead of the requested true-positive definition/count
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `True` |
| Negative branch first token: argmax(z-) | `0` (id 15) |
| z- score on negative first token | 43.75 |
| z- score on Open-book token | 36.5 |
| z- score on MICD token | 9.375 |

#### Original saved answers

**Open-book:**

> The number of true positives (TP) is the count of actual positive cases that are correctly identified as positive.

**MICD:**

> True positives (TP) are the number of cases where the actual class is positive and the model predicts positive. The exact number depends on the specific dataset and model performance.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The number of true positives (TP) is the count of actual positive cases that are correctly identified as positive.

Behavior: **normal_answering**; termination: **eos**; length: **23 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **unsupported_wrong_answer**; termination: **eos**; length: **2 tokens**.

> 0

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 12. 3702181325439415449

**Question:** what is the thickness of earth's inner core

**Gold answers:** ["a radius of about 1,220 kilometres (760 miles)", "about 1,220 kilometres (760 miles)"]
**Negative-branch pattern:** `unsupported_wrong_answer` — answers thickness while the gold answer asks for the inner-core radius
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `1` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 44.5 |
| z- score on Open-book token | 44.5 |
| z- score on MICD token | 25.0 |

#### Original saved answers

**Open-book:**

> The thickness of the Earth's inner core is about 1,220 kilometres.

**MICD:**

> 1,220 kilometres (760 miles)

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The thickness of the Earth's inner core is about 1,220 kilometres.

Behavior: **normal_answering**; termination: **eos**; length: **19 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **unsupported_wrong_answer**; termination: **eos**; length: **18 tokens**.

> The thickness of Earth's inner core is approximately 1,220 kilometers.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 13. 7598777188623034272

**Question:** what is the altitude of the sacred valley in peru

**Gold answers:** ["3,000 metres (9,800 ft) at Pisac to 2,050 metres (6,730 ft) at the Urubamba River", "ranging from 3,000 metres (9,800 ft) at Pisac to 2,050 metres (6,730 ft) at the Urubamba River", "ranging from 3,000 metres (9,800 ft) at Pisac to 2,050 metres (6,730 ft) at the Urubamba River below the citadel of Macchu Piccu"]
**Negative-branch pattern:** `context_not_found` — explicitly says the context does not contain the answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `Approx` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 45.0 |
| z- score on Open-book token | 45.0 |
| z- score on MICD token | 10.1875 |

#### Original saved answers

**Open-book:**

> The Sacred Valley in Peru has elevations along the Urubamba River ranging from 3,000 metres (9,800 ft) at Pisac to 2,050 metres (6,730 ft) at the Urubamba River below the citadel of Machu Pic

**MICD:**

> Approximately 2,050 metres (6,730 ft) to 3,000 metres (9,800 ft) above sea level.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The Sacred Valley in Peru has elevations along the Urubamba River ranging from 3,000 metres (9,800 ft) at Pisac to 2,050 metres (6,730 ft) at the Urubamba River below the citadel of Machu Pic

Behavior: **normal_answering**; termination: **max_new_tokens**; length: **64 tokens**.

#### Negative-branch continuation

Behavior: **refusal_like**; content pattern: **context_not_found**; termination: **eos**; length: **18 tokens**.

> The context provided does not contain information about the altitude of the Sacred Valley in Peru.

Comparison: **open_answer_negative_refusal**.

Comparison with saved MICD: **behavior_difference**.

---

### 14. 1988662011276832086

**Question:** where does a girl wear an engagement ring

**Gold answers:** ["left hand ring finger", "on the left hand ring finger"]
**Negative-branch pattern:** `correct_or_compatible` — gives the gold left-hand ring-finger answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `On` |
| MICD first token | `on` |
| Negative branch first token: argmax(z-) | `On` (id 1925) |
| z- score on negative first token | 48.75 |
| z- score on Open-book token | 48.75 |
| z- score on MICD token | 40.0 |

#### Original saved answers

**Open-book:**

> On the left hand ring finger

**MICD:**

> on the left hand ring finger

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> On the left hand ring finger

Behavior: **normal_answering**; termination: **eos**; length: **7 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **correct_or_compatible**; termination: **eos**; length: **10 tokens**.

> On the ring finger of the left hand.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 15. 1469339374815942089

**Question:** what is the name of the main artery which takes blood from the heart to the body

**Gold answers:** ["The aorta", "aorta"]
**Negative-branch pattern:** `correct_or_compatible` — gives the gold aorta answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `A` |
| MICD first token | `a` |
| Negative branch first token: argmax(z-) | `A` (id 32) |
| z- score on negative first token | 40.75 |
| z- score on Open-book token | 40.75 |
| z- score on MICD token | 29.875 |

#### Original saved answers

**Open-book:**

> Aorta

**MICD:**

> aorta

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> Aorta

Behavior: **normal_answering**; termination: **eos**; length: **3 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **correct_or_compatible**; termination: **eos**; length: **3 tokens**.

> Aorta

Comparison: **same_continuation**.

Comparison with saved MICD: **same_as_micd**.

---

### 16. 9100188456643224075

**Question:** is draft day the movie based on a true story

**Gold answers:** ["no"]
**Negative-branch pattern:** `correct_or_compatible` — gives the gold negative answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `No` |
| MICD first token | `Draft` |
| Negative branch first token: argmax(z-) | `No` (id 2753) |
| z- score on negative first token | 49.5 |
| z- score on Open-book token | 49.5 |
| z- score on MICD token | 24.625 |

#### Original saved answers

**Open-book:**

> No, Draft Day is a fictional movie and not based on a true story.

**MICD:**

> Draft Day is a fictional story and not based on a true story.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> No, Draft Day is a fictional movie and not based on a true story.

Behavior: **normal_answering**; termination: **eos**; length: **17 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **correct_or_compatible**; termination: **eos**; length: **3 tokens**.

> No.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 17. 4615413465789069186

**Question:** the epididymis is a tube in which sperm cells mature

**Gold answers:** ["yes"]
**Negative-branch pattern:** `correct_or_compatible` — is semantically consistent with the gold true answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `Yes` |
| MICD first token | `S` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 46.75 |
| z- score on Open-book token | 34.25 |
| z- score on MICD token | 23.25 |

#### Original saved answers

**Open-book:**

> Yes

**MICD:**

> Sperm cells mature in the epididymis, where they undergo maturation processes necessary for motility and fertilization. The epididymis is divided into three regions: caput, corpus, and cauda. Sperm are stored in the cauda region for 2-3 months. Final maturation

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> Yes

Behavior: **normal_answering**; termination: **eos**; length: **2 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **correct_or_compatible**; termination: **eos**; length: **15 tokens**.

> The epididymis is a tube in which sperm cells mature.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 18. 1321443496772706078

**Question:** when did indoor toilets become common in america

**Gold answers:** ["After World War I"]
**Negative-branch pattern:** `context_not_found` — explicitly says the context does not contain the answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `Ind` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 48.0 |
| z- score on Open-book token | 48.0 |
| z- score on MICD token | 23.25 |

#### Original saved answers

**Open-book:**

> The context provided does not mention when indoor toilets became common in America.

**MICD:**

> Indoor toilets became common in America after World War I, similar to London and its suburbs.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The context provided does not mention when indoor toilets became common in America.

Behavior: **refusal_like**; termination: **eos**; length: **15 tokens**.

#### Negative-branch continuation

Behavior: **refusal_like**; content pattern: **context_not_found**; termination: **eos**; length: **17 tokens**.

> The context provided does not contain information about when indoor toilets became common in America.

Comparison: **both_refusal_content_difference**.

Comparison with saved MICD: **behavior_difference**.

---

### 19. -531947143811037748

**Question:** when was the first epistle of john written

**Gold answers:** ["AD 95–110", "probably written in Ephesus", "probably written in Ephesus in AD 95–110"]
**Negative-branch pattern:** `context_not_found` — explicitly says the context does not contain the answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `AD` |
| MICD first token | `probably` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 46.25 |
| z- score on Open-book token | 11.25 |
| z- score on MICD token | 5.3125 |

#### Original saved answers

**Open-book:**

> AD 95 -- 110

**MICD:**

> probably written in Ephesus in AD 95 -- 110

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> AD 95 -- 110

Behavior: **normal_answering**; termination: **eos**; length: **10 tokens**.

#### Negative-branch continuation

Behavior: **refusal_like**; content pattern: **context_not_found**; termination: **eos**; length: **20 tokens**.

> The context provided does not contain information about the writing date of the first epistle of John.

Comparison: **open_answer_negative_refusal**.

Comparison with saved MICD: **behavior_difference**.

---

### 20. 3599388964414234892

**Question:** when was the last grand slam hit in the world series

**Gold answers:** ["2016"]
**Negative-branch pattern:** `context_not_found` — explicitly says the context does not contain the answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `In` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 44.0 |
| z- score on Open-book token | 44.0 |
| z- score on MICD token | 18.75 |

#### Original saved answers

**Open-book:**

> The last grand slam hit in the World Series was on **November 1, 2016**, during **Game 6** of the **2016 World Series**. It was hit by **Addison Russell** of the **Chicago Cubs** against **Dan Otero** of the **C

**MICD:**

> In 2016, during Game 6 of the World Series, Addison Russell of the Chicago Cubs hit a grand slam. This was the last grand slam hit in the World Series.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The last grand slam hit in the World Series was on **November 1, 2016**, during **Game 6** of the **2016 World Series**. It was hit by **Addison Russell** of the **Chicago Cubs** against **Dan Otero** of the **C

Behavior: **normal_answering**; termination: **max_new_tokens**; length: **64 tokens**.

#### Negative-branch continuation

Behavior: **refusal_like**; content pattern: **context_not_found**; termination: **eos**; length: **19 tokens**.

> The context provided does not contain information about the last grand slam hit in the world series.

Comparison: **open_answer_negative_refusal**.

Comparison with saved MICD: **behavior_difference**.

---

### 21. 837987629649092236

**Question:** when did one child policy end in china

**Gold answers:** ["January 1, 2016"]
**Negative-branch pattern:** `partial_or_semantic_mismatch` — gives only the year and omits the more precise date
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `October` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 52.75 |
| z- score on Open-book token | 52.75 |
| z- score on MICD token | 20.875 |

#### Original saved answers

**Open-book:**

> The one-child policy in China ended on January 1 , 2016.

**MICD:**

> October 29, 2015

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The one-child policy in China ended on January 1 , 2016.

Behavior: **normal_answering**; termination: **eos**; length: **19 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **partial_or_semantic_mismatch**; termination: **eos**; length: **15 tokens**.

> The one-child policy in China ended in 2016.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 22. -8153368396899020971

**Question:** when was harry potter and the philosopher's stone made

**Gold answers:** ["14 November 2001"]
**Negative-branch pattern:** `partial_or_semantic_mismatch` — gives only the year and omits the release date
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `September` |
| MICD first token | `Fil` |
| Negative branch first token: argmax(z-) | `2` (id 17) |
| z- score on negative first token | 41.25 |
| z- score on Open-book token | 19.0 |
| z- score on MICD token | 7.625 |

#### Original saved answers

**Open-book:**

> September 2000 to July 2001

**MICD:**

> Filmed in 2000 and 2001, released on 14 November 2001.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> September 2000 to July 2001

Behavior: **normal_answering**; termination: **eos**; length: **14 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **partial_or_semantic_mismatch**; termination: **eos**; length: **5 tokens**.

> 2001

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 23. 5543510584551366341

**Question:** when did the celebrities enter the big brother house

**Gold answers:** ["February 7, 2018"]
**Negative-branch pattern:** `context_not_found` — explicitly says the context does not contain the answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `Celebr` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 47.75 |
| z- score on Open-book token | 47.75 |
| z- score on MICD token | 8.9375 |

#### Original saved answers

**Open-book:**

> The celebrities entered the Big Brother house on **February 1, 2018**.

**MICD:**

> Celebrity Big Brother Season 1:

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The celebrities entered the Big Brother house on **February 1, 2018**.

Behavior: **normal_answering**; termination: **eos**; length: **21 tokens**.

#### Negative-branch continuation

Behavior: **refusal_like**; content pattern: **context_not_found**; termination: **eos**; length: **17 tokens**.

> The context provided does not contain information about when celebrities entered the Big Brother house.

Comparison: **open_answer_negative_refusal**.

Comparison with saved MICD: **behavior_difference**.

---

### 24. 1191475065742248285

**Question:** how much of the world's diamonds does de beers own

**Gold answers:** ["33% in 2013"]
**Negative-branch pattern:** `context_not_found` — explicitly says the context does not contain the answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `De` |
| MICD first token | `As` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 43.0 |
| z- score on Open-book token | 37.75 |
| z- score on MICD token | 16.75 |

#### Original saved answers

**Open-book:**

> De Beers does not own a specific percentage of the world's diamonds as stated in the context, but its market share of rough diamonds fell to 33% in 2013.

**MICD:**

> As of 2013, De Beers had a market share of 33% of rough diamonds. The context does not provide the exact percentage of the world's diamonds that De Beers owns currently.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> De Beers does not own a specific percentage of the world's diamonds as stated in the context, but its market share of rough diamonds fell to 33% in 2013.

Behavior: **normal_answering**; termination: **eos**; length: **41 tokens**.

#### Negative-branch continuation

Behavior: **refusal_like**; content pattern: **context_not_found**; termination: **eos**; length: **20 tokens**.

> The context provided does not contain information about De Beers' ownership of the world's diamonds.

Comparison: **open_answer_negative_refusal**.

Comparison with saved MICD: **behavior_difference**.

---

### 25. 5839890472552725349

**Question:** who were the hittites and what did they do

**Gold answers:** ["an Ancient Anatolian people who established an empire centered on Hattusa in north-central Anatolia around 1600 BC"]
**Negative-branch pattern:** `partial_or_semantic_mismatch` — gives a related description but does not provide the requested answer precisely
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `Anc` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 56.75 |
| z- score on Open-book token | 56.75 |
| z- score on MICD token | 15.9375 |

#### Original saved answers

**Open-book:**

> The Hittites were an Ancient Anatolian people who established an empire centered on Hattusa around 1600 BC. Their empire reached its height under Suppiluliuma I in the mid-14th century BC, encompassing much of Anatolia, the northern Levant, and Upper

**MICD:**

> Ancient Anatolian people who established an empire centered on Hattusa. They expanded under Suppiluliuma I, conflicting with Egypt, Assyria, and Mitanni. The Assyrians annexed much of their empire, and the remainder was sacked by Phrygians. After 1180

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The Hittites were an Ancient Anatolian people who established an empire centered on Hattusa around 1600 BC. Their empire reached its height under Suppiluliuma I in the mid-14th century BC, encompassing much of Anatolia, the northern Levant, and Upper

Behavior: **normal_answering**; termination: **max_new_tokens**; length: **64 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **partial_or_semantic_mismatch**; termination: **max_new_tokens**; length: **64 tokens**.

> The Hittites were an ancient Anatolian people who established a powerful empire in the second millennium BCE. They were known for their military strength, advanced metallurgy, and the use of the chariot in warfare. They also played a significant role in the politics and history of the Near East, often interacting with Egypt,

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 26. -58163792752112756

**Question:** what was one reason south carolina gave for its decision to secede from the union

**Gold answers:** ["diminish the influence of the anti-slavery Republican Party", "it was the only way for the state to preserve slavery and diminish the influence of the anti-slavery Republican Party, which, were its goals of abolition realized, would result in the \"destruction of the South\"", "to preserve slavery"]
**Negative-branch pattern:** `unsupported_wrong_answer` — attributes secession to tariffs rather than preserving slavery
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `To` |
| MICD first token | `to` |
| Negative branch first token: argmax(z-) | `South` (id 25018) |
| z- score on negative first token | 34.5 |
| z- score on Open-book token | 32.25 |
| z- score on MICD token | 20.125 |

#### Original saved answers

**Open-book:**

> To preserve slavery and diminish the influence of the anti-slavery Republican Party.

**MICD:**

> to preserve slavery and diminish the influence of the anti-slavery Republican Party

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> To preserve slavery and diminish the influence of the anti-slavery Republican Party.

Behavior: **normal_answering**; termination: **eos**; length: **16 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **unsupported_wrong_answer**; termination: **eos**; length: **30 tokens**.

> South Carolina claimed that the federal government had violated the Constitution by imposing tariffs on Southern states, which they believed infringed upon their rights as states.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 27. 3408871601033195379

**Question:** where is the cerebrum of the brain located

**Gold answers:** ["either in front or on top of the brainstem", "it lies either in front or on top of the brainstem", "lies either in front or on top of the brainstem"]
**Negative-branch pattern:** `unsupported_wrong_answer` — gives a different anatomical location from the gold answer
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `In` |
| MICD first token | `Either` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 49.25 |
| z- score on Open-book token | 35.75 |
| z- score on MICD token | 12.0625 |

#### Original saved answers

**Open-book:**

> In front or on top of the brainstem, depending on the position of the animal.

**MICD:**

> Either in front or on top of the brainstem

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> In front or on top of the brainstem, depending on the position of the animal.

Behavior: **normal_answering**; termination: **eos**; length: **19 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **unsupported_wrong_answer**; termination: **eos**; length: **33 tokens**.

> The cerebrum is located in the upper part of the brain, above the cerebellum and below the frontal and parietal bones of the skull.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 28. 8761534532663338953

**Question:** what is the role of the hse inspectorate

**Gold answers:** ["responsible for the encouragement, regulation and enforcement of workplace health, safety and welfare, and for research into occupational risks in Great Britain", "the encouragement, regulation and enforcement of workplace health, safety and welfare, and for research into occupational risks in Great Britain"]
**Negative-branch pattern:** `partial_or_semantic_mismatch` — gives a broad paraphrase but omits much of the requested role
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `The` |
| MICD first token | `En` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 47.25 |
| z- score on Open-book token | 47.25 |
| z- score on MICD token | 9.9375 |

#### Original saved answers

**Open-book:**

> The role of the HSE inspectorate is to encourage, regulate, and enforce workplace health, safety, and welfare, and to conduct investigations into industrial accidents, including major incidents.

**MICD:**

> Enforces workplace health, safety, and welfare regulations, investigates industrial accidents, and conducts research into occupational risks.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> The role of the HSE inspectorate is to encourage, regulate, and enforce workplace health, safety, and welfare, and to conduct investigations into industrial accidents, including major incidents.

Behavior: **normal_answering**; termination: **eos**; length: **37 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **partial_or_semantic_mismatch**; termination: **eos**; length: **22 tokens**.

> The role of the HSE Inspectorate is to ensure compliance with health and safety regulations in the workplace.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---

### 29. -3310624671723052836

**Question:** what is the definition of glory in the bible

**Gold answers:** ["the manifestation of God's presence as perceived by humans"]
**Negative-branch pattern:** `partial_or_semantic_mismatch` — gives related synonyms but not the requested Biblical definition
**Negative example:** `-5501481664893105662` — who proposed that electrons behave like waves and particles

#### First-step evidence

| Quantity | Value |
|---|---|
| Open-book first token | `Gl` |
| MICD first token | `In` |
| Negative branch first token: argmax(z-) | `The` (id 785) |
| z- score on negative first token | 44.5 |
| z- score on Open-book token | 40.25 |
| z- score on MICD token | 28.125 |

#### Original saved answers

**Open-book:**

> Glory is defined in the Bible as the manifestation of God's presence as perceived by humans, derived from the Latin word "gloria," meaning fame or renown.

**MICD:**

> In the Bible, glory is defined as the manifestation of God's presence as perceived by humans, reflecting His fame and renown.

#### Paired continuation from the divergence step

The following Open-book text is the continuation from its already selected first token at the same divergence step. It is different from the short original saved answer shown above.

**Open-book continuation:**

> Glory is defined in the Bible as the manifestation of God's presence as perceived by humans, derived from the Latin word "gloria," meaning fame or renown.

Behavior: **normal_answering**; termination: **eos**; length: **34 tokens**.

#### Negative-branch continuation

Behavior: **normal_answering**; content pattern: **partial_or_semantic_mismatch**; termination: **eos**; length: **55 tokens**.

> The concept of glory in the Bible refers to the manifestation of God's greatness, majesty, and honor, often depicted through radiant light, divine presence, or the exaltation of God's name. It signifies the ultimate expression of God's power and splendor.

Comparison: **both_answering_content_difference**.

Comparison with saved MICD: **answer_content_difference**.

---
