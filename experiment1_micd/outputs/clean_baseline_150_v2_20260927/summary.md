# Clean 150-example baseline

This run uses the same NQ dataset, c+ construction, c- construction, model, and four decoding methods as the existing baseline. The user instruction is the short-answer prompt shared by all four methods.

## Configuration

- Model: `/mnt/data/xiaowenxi/models/Qwen3-8B`
- Dataset: `NQ`
- Samples: `150`
- Alpha: `1.0`
- max_new_tokens: `64`
- Judge: `same local Qwen3-8B checkpoint`

## Results

| Method | N | EM | F1 mean | Contains | EOS | Length truncated | Judge YES |
|---|---:|---:|---:|---:|---:|---:|---:|
| closed_book | 150 | 12 (0.080) | 0.239 | 28 | 145 | 5 | 59 / 150 |
| open_book | 150 | 59 (0.393) | 0.632 | 101 | 139 | 11 | 123 / 150 |
| cad | 150 | 54 (0.360) | 0.595 | 93 | 133 | 17 | 114 / 150 |
| micd | 150 | 50 (0.333) | 0.592 | 100 | 142 | 8 | 125 / 150 |

## Evaluation notes

EM uses lowercase, whitespace, and punctuation normalization against any NQ alias. F1 is token-overlap F1 over the same normalized text. Contains-answer is the historical case-insensitive substring rule. The judge is the same local Qwen3-8B checkpoint used for generation, so it is an auxiliary, non-independent signal rather than an independent human-quality evaluation.

`length_truncated` means the generation reached `max_new_tokens` without ending in EOS. This is recorded separately from answer correctness.
