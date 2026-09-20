# Evaluation v2: shared contains-answer analysis

## Evaluator definitions

Primary evaluator: the exact Experiment 1 `run.py` rule: `any(alias.lower() in answer.lower() for alias in gold_answers)`. It is case-insensitive substring matching only; it does not remove punctuation, normalize whitespace, tokenize, or require a word boundary.

Experiment 2's stored `contains_answer` used a different rule in `experiment2_random_cminus.py`: lowercase, strip, collapse whitespace, remove Unicode punctuation, then substring matching. The primary counts below recompute both experiments with the Experiment 1 rule.

## experiment1_fixed_cminus

Records: 300.
Unified contains-answer totals: closed_book=32, open_book=99, cad=104, micd=89.
Normalized exact-match totals: closed_book=0, open_book=0, cad=2, micd=0.
MICD outcomes: C_open_wrong_method_correct=19, A_open_correct_method_correct=70, D_open_wrong_method_wrong=182, B_open_correct_method_wrong=29.
CAD outcomes: C_open_wrong_method_correct=34, B_open_correct_method_wrong=29, D_open_wrong_method_wrong=167, A_open_correct_method_correct=70.

Stored `contains_answer` totals: closed_book=32, open_book=99, cad=104, micd=89.
Stored `exact_match` totals: closed_book=0, open_book=0, cad=1, micd=0.

## experiment2_random_cminus

Records: 100.
Unified contains-answer totals: closed_book=21, open_book=57, cad=59, micd=57.
Normalized exact-match totals: closed_book=15, open_book=49, cad=50, micd=50.
MICD outcomes: D_open_wrong_method_wrong=39, B_open_correct_method_wrong=4, A_open_correct_method_correct=53, C_open_wrong_method_correct=4.
CAD outcomes: C_open_wrong_method_correct=5, A_open_correct_method_correct=54, D_open_wrong_method_wrong=38, B_open_correct_method_wrong=3.

Stored `contains_answer` totals: closed_book=21, open_book=59, cad=62, micd=60.
Stored `exact_match` totals: closed_book=15, open_book=51, cad=52, micd=51.

## Evaluation risks observed in code

- Complete-sentence predictions can be marked correct when an answer alias occurs anywhere as a substring.
- Punctuation, whitespace boundaries, numeric boundaries, and alias ambiguity are not handled by the original Experiment 1 evaluator.
- A short alias can match a longer unrelated string; this is a possible false positive, not a claim that every observed match is wrong.
- Experiment 2's stored contains field is not the same evaluator as Experiment 1's stored field because it additionally strips punctuation and normalizes whitespace.

## Assessment

For the current Experiment 1 generation style, the shared contains-answer rule is more usable as a primary descriptive correctness signal than strict normalized exact match because many predictions are explanatory complete sentences containing the short alias. It remains a substring heuristic and should be reported with its limitations; it is not a clean exact-answer metric.
