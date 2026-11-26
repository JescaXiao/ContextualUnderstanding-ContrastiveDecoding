# Clean 150-example baseline

This run uses the same NQ dataset, c+ construction, c- construction, model, and four decoding methods as the existing baseline. The user instruction is the short-answer prompt shared by all four methods.

## Configuration

- Model: `/mnt/data/xiaowenxi/models/Qwen3-8B`
- Dataset: `NQ`
- Samples: `2`
- Alpha: `1.0`
- max_new_tokens: `64`
- Judge: `same local Qwen3-8B checkpoint`

## Results

| Method | N | EM | F1 mean | Contains | EOS | Length truncated | Judge YES |
|---|---:|---:|---:|---:|---:|---:|---:|
| closed_book | 2 | 0 (0.000) | 0.000 | 0 | 2 | 0 | 0 / 2 |
| open_book | 2 | 0 (0.000) | 0.417 | 1 | 2 | 0 | 1 / 2 |
| cad | 2 | 1 (0.500) | 0.500 | 2 | 1 | 1 | 1 / 2 |
| micd | 2 | 0 (0.000) | 0.333 | 0 | 1 | 1 | 1 / 2 |

## Evaluation notes

EM uses lowercase, whitespace, and punctuation normalization against any NQ alias. F1 is token-overlap F1 over the same normalized text. Contains-answer is the historical case-insensitive substring rule. The judge is the same local Qwen3-8B checkpoint used for generation, so it is an auxiliary, non-independent signal rather than an independent human-quality evaluation.

`length_truncated` means the generation reached `max_new_tokens` without ending in EOS. This is recorded separately from answer correctness.
