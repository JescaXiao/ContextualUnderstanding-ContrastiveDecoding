# Dataset Inputs

The original NQ data is deliberately not committed. The experiment requires
the official Natural Questions annotations, including the document tokens and
long/short answer annotations; NQ-Open is not a substitute.

`prepare_nq.py` accepts official NQ JSONL/JSONL.GZ files or the original-NQ
Hugging Face Parquet representation and writes the local TSV format:

```text
example_id    question    gold_ctx    answers
```

`gold_ctx` is extracted from the annotated long-answer span. `answers` stores
the deduplicated short-answer and yes/no aliases. The generated TSV, rejection
JSONL, and statistics JSON are local artifacts and are ignored by Git.
