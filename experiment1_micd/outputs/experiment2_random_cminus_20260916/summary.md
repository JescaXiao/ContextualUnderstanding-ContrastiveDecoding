# Experiment 2: Random c-

Model: Qwen3-8B
Dataset: NQ
Sample size: 100
Alpha: 1.0
Seed: 42

c+: gold context
c-: random unrelated passage

## Overall results

| Method | Exact Match | Accuracy |
|---|---:|---:|
| closed_book | 15/100 | 15.00% |
| open_book | 51/100 | 51.00% |
| cad | 52/100 | 52.00% |
| micd | 51/100 | 51.00% |

## c- checks
Unique negative_example_id: 89
negative_example_id == example_id: 0
c- == c+: 0

## MICD vs Open-book
{'method_correct_open_wrong': 3, 'method_wrong_open_correct': 3, 'both_correct': 48, 'both_wrong': 46}

## CAD vs Open-book
{'method_correct_open_wrong': 4, 'method_wrong_open_correct': 3, 'both_correct': 48, 'both_wrong': 45}

## Full-logit note
No full-vocabulary logits were saved in Experiment 2. Therefore z0/z+/z- top-k raw score fields that were absent from results.jsonl remain blank in topk_analysis.csv; probabilities are preserved from the completed run. Difference and CAD/MICD score fields present in results.jsonl are exported.
