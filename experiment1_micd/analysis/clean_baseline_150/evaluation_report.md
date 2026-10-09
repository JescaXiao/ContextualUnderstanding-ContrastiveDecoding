# Evaluation v3: clean-150 existing answers

This is an offline re-analysis of the existing 150 records. No model was run and no source results or continuation files were changed.

## Three explicit evaluation fields

Each method/example row contains:

- `answered`: false for an explicit refusal or an output that is only an unfinished answer-introduction prefix.
- `answer_correct`: the Qwen3-14B label, with transparent guards for refusal, incomplete prefix, Yes/No contradiction, and premise denial without the gold answer.
- `context_supported`: a deterministic lexical field: true when at least one gold alias occurs as a token sequence in the current c+; this is not a semantic context judge.

The raw Qwen3-14B label and the correction reason are preserved separately. `REFUSAL` is never counted as correct and is not silently merged into an incorrect answer in the per-example table.

## Raw and final labels

| Method | Raw correct | Raw incorrect | Raw refusal | Final correct | Final incorrect | Final refusal |
|---|---:|---:|---:|---:|---:|---:|
| Closed-book | 71 | 78 | 1 | 71 | 78 | 1 |
| Open-book | 131 | 18 | 1 | 130 | 17 | 3 |
| CAD | 127 | 20 | 3 | 126 | 20 | 4 |
| MICD | 133 | 17 | 0 | 131 | 17 | 2 |

The rightmost three columns are the final three-class view. `INCORRECT` means the model attempted an answer but the corrected evaluation did not accept it; `REFUSAL` is kept separate.

## Context support field

`context_supported` is not an additional 14B semantic judgment because that decision was not saved in the original judge output. It is a deterministic lexical proxy: at least one normalized gold alias occurs as a token sequence in c+. The method is recorded in every row as `gold_alias_token_sequence_in_c_plus`.

## Answer-status counts

| Method | Answered | Not answered/refusal | Correct | Incorrect attempt | Lexically supported c+ |
|---|---:|---:|---:|---:|---:|
| Closed-book | 149 | 1 | 71 | 78 | 132 |
| Open-book | 145 | 5 | 130 | 17 | 132 |
| CAD | 143 | 7 | 126 | 20 | 132 |
| MICD | 146 | 4 | 131 | 17 | 132 |

## Corrected raw-judge cases

The conservative quality guards changed `4` raw `CORRECT` labels to not-correct.

| Example ID | Method | Reason | Answer | Gold aliases |
|---|---|---|---|---|
| `-1003552412210538439` | MICD | corrected_incomplete_answer | Based on the list of All-Ireland hurling winners: | ["Henry Shefflin"] |
| `-551363795407275714` | MICD | corrected_premise_denial_without_gold_answer | There is **no current 5000 dollar bill** in circulation in the United States. The U.S. government has not issued a $5,000 bill since 1969.  | ["James Madison"] |
| `-1518558568399916314` | Open-book | corrected_yes_no_conflict | A concealed carry permit is required for carrying a firearm concealed on one's person, in a vehicle, or during a declared state of emergency. Open carry is allowed with a license in most areas, except in Philadelphia and ... | ["no"] |
| `-1518558568399916314` | CAD | corrected_yes_no_conflict | A concealed carry permit, known as a License to Carry Firearms (LTCF), is required for carrying a firearm concealed on one's person, in a vehicle, or during a declared state of emergency. Open carry is allowed yes, but u ... | ["no"] |

## Paired outcomes

`paired_group` is the primary paired classification: A/B/C/D are used only when neither method is a refusal; otherwise the row is `REFUSAL_IN_PAIR`. `paired_group_correctness_only` is retained as a diagnostic view that treats refusal as not-correct.

| Comparison | A | B | C | D | Refusal pair |
|---|---:|---:|---:|---:|---:|
| Open-book -> MICD | 126 | 4 | 4 | 12 | 4 |
| Open-book -> CAD | 123 | 5 | 2 | 14 | 6 |

## Limitations

The existing 14B outputs were not regenerated. Therefore this pass cannot add a semantic judge decision that was never saved. The context column is deliberately labeled as a lexical proxy, and the raw judge label remains available for audit.
