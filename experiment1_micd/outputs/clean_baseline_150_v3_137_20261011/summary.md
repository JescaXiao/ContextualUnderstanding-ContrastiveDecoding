# Clean baseline after long-context exclusions

This run uses the same NQ dataset, c+ construction, c- construction, model, and four decoding methods as the existing baseline, after excluding the 13 examples whose Open-book input exceeded 2048 tokens and truncated the instruction. The user instruction is the short-answer prompt shared by all four methods.

## Configuration

- Model: `/mnt/data/xiaowenxi/models/Qwen3-8B`
- Dataset: `NQ`
- Samples: `137`
- Alpha: `1.0`
- max_new_tokens: `128`
- Judge: not run

## Results

| Method | N | EM | Contains answer | EOS | Length truncated |
|---|---:|---:|---:|---:|---:|
| closed_book | 137 | 12 (0.088) | 27 (0.197) | 137 | 0 |
| open_book | 137 | 59 (0.431) | 95 (0.693) | 136 | 1 |
| cad | 137 | 54 (0.394) | 90 (0.657) | 137 | 0 |
| micd | 137 | 49 (0.358) | 96 (0.701) | 137 | 0 |

## Evaluation notes

EM uses lowercase, whitespace, and punctuation normalization against any NQ alias. Contains-answer is the historical case-insensitive substring rule against any alias. No judge is run in this rerun.

`length_truncated` means the generation reached `max_new_tokens` without ending in EOS. This is recorded separately from answer correctness.
