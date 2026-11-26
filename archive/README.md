# Raw-data inventory

This directory inventories local artifacts that are intentionally not stored in
Git. It contains metadata only, not NPZ arrays, model weights, or private
credentials.

## Files

- `NPZ_RAW_DATA_MANIFEST.csv`: one row for each of the 3,756 NPZ files. It
  records relative path, byte size, SHA-256, experiment, method, purpose,
  fields, shapes, dtype, retention class, analysis dependency, and a
  regeneration command.
- `NPZ_SHA256SUMS`: relative-path checksum file for verifying an independent
  backup from the root of `experiment1_micd/`.
- `NPZ_INSPECTION_ERRORS.txt`: result of opening every NPZ ZIP container and
  parsing every NPY header without loading the arrays. `none` means all files
  passed.
- `EXTERNAL_ONLY_ARTIFACTS.csv`: files in the original experiment tree whose
  content is not present anywhere in the Git worktree after archival. This is
  the authoritative boundary between the Git archive and the required
  external backup.

## NPZ summary

| Experiment | Files | Bytes | GiB | Class |
|---|---:|---:|---:|---|
| `experiment1_formal_20260915` | 1,200 | 24,497,943,808 | 22.815 | must keep |
| four original `stage2_*` runs | 400 | 8,112,792,335 | 7.556 | must keep |
| four `distance_expand_500/*_new400` runs | 1,600 | 32,623,619,368 | 30.383 | must keep |
| `clean_baseline_150_v3_137_20261011` | 548 | 12,947,907,487 | 12.059 | recommended |
| two single-example runs | 8 | 34,238,400 | 0.032 | regenerable |
| **Total** | **3,756** | **78,216,501,398** | **72.845** | |

All 3,756 files contain the same five keys: `z0`, `zp`, `zm`,
`zp_minus_z0`, and `zp_minus_zm`. Each value is a two-dimensional `float32`
array shaped `(generation_steps, 151936)`. Generation steps vary by file.

The `results.jsonl` files preserve generated IDs and answers, selected-token
probabilities, top-k records, prompts/contexts, seeds, and evaluation labels.
The tracked CSV/JSON/Markdown artifacts preserve the reported analyses. They do
not preserve the score of every vocabulary item, so they cannot replace NPZ
files for new full-distribution analyses or exact recomputation of the existing
mechanism/distance tables.

## Backup verification

From the independently copied `experiment1_micd/` root:

```bash
sha256sum --check /path/to/repository/archive/NPZ_SHA256SUMS
```

Do not interpret a successful GitHub push as verification of these files. No
NPZ payload is tracked by Git.
