# Clean-150 Audit

The current independent evaluation is the all-150 Qwen3-14B-AWQ pass:

- `judge_all150_qwen14.py`: rejudges all 150 records and then selects B/C.
- `b_c_readable_qwen14_all150.md`: readable report for the newly selected B/C cases.
- `phase1_first_divergence_record_qwen14.md`: first-divergence counts and `z0`/`-z-` decomposition.
- `first_divergence_contribution_qwen14_bc.csv`: token-level contribution table for the new B/C subset.

`judge_bc_qwen14.py` is a reusable helper imported by the all-150 script. The
raw judge JSONL and generated CSV are local analysis artifacts and are ignored
by Git. The clean-150 run uses a fixed `c-`; see the project README for its
identity and provenance.

The older same-Qwen B/C reports were removed after the independent all-150
rejudgment. The general audit tables one directory above remain because they
are still useful for reproducing first-divergence calculations.
