# Contrastive Decoding final archive report

Audit date: 2026-11-26 (Asia/Shanghai).

## Executive status

The Git archive now contains all discovered experiment source code, prompts and
fixed configurations, deterministic manifests/seeds, all generated output
JSONL files, compact metadata/summaries, missing analysis tables/figures, and
the final NQ-Swap/FaithEval/Clean-137 artifacts. Large NPZ logits, model weights,
the prepared NQ TSV, and regenerable top-k CSV exports remain outside Git.

**The original experiment directory is not yet safe to delete.** GitHub is not
a backup of the 72.845 GiB NPZ payload. An independent backup destination was
not supplied during this audit, so the raw-data copy and checksum verification
remain a required user action.

## Git and GitHub verification

- Remote: `https://github.com/JescaXiao/ContextualUnderstanding-ContrastiveDecoding.git`
- Pre-archive local, fetched `origin/main`, and direct `ls-remote` commit:
  `370897ee92f8b25c5d53e2c46f755db73d581e36`; ahead/behind was `0/0`.
- Anonymous GitHub API access returned 404 while authenticated Git fetch worked,
  so the repository is private or otherwise hidden from anonymous users.
- `git push --dry-run origin HEAD:refs/heads/archive-permission-check` reported a
  new branch would be accepted; no branch was actually created.
- Final commit/push equality must be checked again after this report is committed.

## Audit method and content comparison

Both directory trees were enumerated and every regular file was hashed with
SHA-256. The original tree contained 4,058 files and the pre-archive repository
worktree contained 238 files, but only 132 were tracked by Git. This distinction
matters: a clean `git status` had hidden many ignored local results. Content
hashes, rather than relative names, were used, so moved/refactored identical
files counted as archived.

Before this archive pass, 198 original files had identical content somewhere in
the local repository worktree, but only 120 were represented by Git-tracked
content. After explicitly tracking 156 experiment artifacts, 273 original files
are represented by the final index; a single added file can represent more than
one byte-identical original. The remaining 3,785 entries are enumerated in
`archive/EXTERNAL_ONLY_ARTIFACTS.csv`:

| External-only class | Files | Bytes | Meaning |
|---|---:|---:|---|
| NPZ raw logits | 3,756 | 78,216,501,398 | independent backup required |
| regenerable top-k/token CSV | 18 | 139,648,879 | derived from tracked JSONL; optional backup |
| prepared NQ TSV + rejection audit | 2 | 1,483,958 | external dataset; backup required, do not upload blindly |
| Python bytecode | 8 | 134,599 | disposable cache |
| plot error marker | 1 | 50 | disposable failed-command output |

No original file was deleted, overwritten, or modified.

## Fully archived in Git

- All 31 discovered Python source files from the original experiment tree,
  including `make_v3_disagreement_report.py` added in this pass.
- Runner configuration, prompts, alpha values, sample sizes, seeds, manifests,
  negative-context policies, and dataset preprocessing code.
- Every output `results.jsonl`, including formal, Stage 2, 400-row extensions,
  clean baselines, single-example/smoke runs, and the final Clean-137 run.
- Evaluation/analysis scripts, reports, statistics, small CSV/JSON artifacts,
  and all missing mechanism/distance figures and tables.
- NQ-Swap and FaithEval Parquet snapshots, manifests, formal answers, compact
  token traces, judge outputs, manual review records, figures, checksums, and
  reproduction snapshots.
- Original `environment.yml` plus the new `environment-qwen3.yml` and observed
  dependency/model metadata in `REPRODUCIBILITY.md`.

## Added in this archive pass

- 156 newly tracked experiment artifacts totaling 229,958,857 bytes (about
  219.3 MiB): all generated output JSONL, previously ignored metadata/summaries,
  analysis CSV/PNG/Markdown outputs, one missing analysis script, and two
  compact single-example CSVs.
- `ARCHIVE_REPORT.md`, `REPRODUCIBILITY.md`, and the `archive/` inventories.
- A minimal Qwen3 environment specification.
- Expanded secret/credential ignore patterns in `.gitignore`.

The large `topk_analysis.csv` exports were not added because their source JSONL
and generating code are archived. The full external paths and hashes remain in
the external-only manifest.

## NPZ assessment

All 3,756 NPZ files were opened and every embedded NPY header was parsed. There
were zero container/header errors. All contain `z0`, `zp`, `zm`,
`zp_minus_z0`, and `zp_minus_zm`, stored as two-dimensional float32 arrays with
vocabulary width 151,936.

| Retention | Files | GiB | Rationale |
|---|---:|---:|---|
| must keep externally | 3,200 | 60.754 | direct inputs to mechanism, comparison, Stage 2, and 2,000-row distance analyses |
| recommended externally | 548 | 12.059 | final Clean-137 full distributions; JSONL preserves reported outcomes/top-k but not all logits |
| regenerable | 8 | 0.032 | two single-example runs whose reports/compact CSVs are tracked |

The 3,200 must-keep files comprise the formal 300-row run (1,200 files), four
100-row Stage 2 runs (400), and four 400-row extensions (1,600). Exact rows,
sizes, purposes, shapes, checksums, dependencies, and regeneration commands are
in `archive/NPZ_RAW_DATA_MANIFEST.csv`.

There are 221 repeated-content NPZ hash groups and 308 redundant file copies,
representing up to 4.635 GiB of physical duplication. Many are legitimately
referenced by distinct method paths in JSONL. Do not delete them merely because
their bytes match; path-aware deduplication or hard-linking requires a separate
review and fresh checksum validation.

## Not backed up by Git / not exactly reproducible

- The NPZ payloads listed above.
- `dataset/nq_dev_shard00_gold_context.tsv` and its rejection JSONL. They must be
  independently backed up or regenerated from official NQ annotations.
- Model weights. The observed local sizes were about 16 GiB for Qwen3-8B,
  9.4 GiB for Qwen3-14B-AWQ, and 419 MiB for Contriever. These paths are outside
  the two audited project directories and were not copied.
- Clean-baseline-v2 NPZ traces were already absent. Existing derived outputs
  survive, but exact full-logit recomputation is impossible without rerunning.
- Exact Qwen model revisions and full weight hashes were not recorded; only
  identifiers and metadata checksums are available.
- The original NAACL runner's external benchmark/retrieval inputs are not in
  this checkout.

## Security and upload policy

The repository is hidden from anonymous access and the current credential has
push permission. `.gitignore` excludes NPZ/NPY, weights, checkpoints, caches,
raw NQ data, environment secrets, common credential files, and generated bulk
traces. Before commit, staged content must pass both a secret-pattern scan and a
large-file scan. No API key, private key, authentication file, model weight, or
NPZ is intended for upload.

NQ-Swap and FaithEval data are published upstream datasets; their tracked local
snapshots were already part of the project archive. The prepared official-NQ
TSV remains excluded to avoid redistributing source-derived data without a
separate license review.

## Expected space recovery

Measured apparent sizes on 2026-11-26:

| Candidate | Bytes | GiB | Preconditions |
|---|---:|---:|---|
| original `outputs/` | 78,598,595,754 | 73.201 | independent raw backup copied and checksum-verified |
| entire original experiment tree | 78,634,024,983 | 73.234 | outputs + NQ TSV/rejection audit independently backed up; Git push verified |
| regenerable top-k/token CSV only | 139,648,879 | 0.130 | tracked JSONL and generating scripts verified |
| Python bytecode only | 134,599 | 0.00013 | none; cache only |

Deleting only caches will not materially relieve the 99%-full filesystem. The
meaningful recovery is approximately 73.2 GiB, but it is conditional on an
external raw-data backup. Model directories could release another roughly
25.8 GiB, but they are outside this audit's deletion scope and should be removed
only after confirming re-download access or a separate weight backup.

## Backup, verification, and cleanup commands (review only)

The following commands were **not executed**. Replace `/backup/location` with a
real filesystem that is not the current nearly-full disk.

```bash
# 1. Copy without creating a local archive or duplicate on /mnt/data.
rsync -aHAX --info=progress2 --partial \
  /mnt/data/xiaowenxi/experiment1_micd/ \
  /backup/location/experiment1_micd/

# 2. Verify the complete tree is unchanged between source and destination.
rsync -aHAXn --delete --checksum \
  /mnt/data/xiaowenxi/experiment1_micd/ \
  /backup/location/experiment1_micd/

# 3. Verify every NPZ payload using the Git-tracked checksum list.
cd /backup/location/experiment1_micd
sha256sum --check \
  /path/to/ContextualUnderstanding-ContrastiveDecoding/archive/NPZ_SHA256SUMS

# 4. Confirm the two external NQ files against the hashes in the manifest.
python3 -c 'import csv; [print(r["sha256"]+"  "+r["relative_path"]) for r in csv.DictReader(open("/path/to/ContextualUnderstanding-ContrastiveDecoding/archive/EXTERNAL_ONLY_ARTIFACTS.csv")) if r["status"]=="external_dataset_do_not_upload"]' \
  > /tmp/micd-nq-sha256sums
sha256sum --check /tmp/micd-nq-sha256sums
```

Only after all checks report no difference/failure and the final Git commit is
visible on `origin/main`, review one of these explicit cleanup choices:

```bash
# Small, unconditional cache cleanup (about 135 KB):
find /mnt/data/xiaowenxi/experiment1_micd -type d -name __pycache__ -prune -print
find /mnt/data/xiaowenxi/experiment1_micd -type d -name __pycache__ -prune -exec rm -rf -- {} +

# Main space recovery after independent backup verification (about 73.2 GiB):
rm -rf -- /mnt/data/xiaowenxi/experiment1_micd/outputs

# Alternative full original-tree cleanup after NQ external files are also verified
# and the Git checkout has been tested on another machine (about 73.23 GiB):
rm -rf -- /mnt/data/xiaowenxi/experiment1_micd
```

Do not run both output-only and full-tree commands. Keep the Git checkout at
`projects/ContextualUnderstanding-ContrastiveDecoding`; it is the code archive.

## Full restoration sequence

1. Clone the repository at the final archived commit.
2. Create the Qwen3 or original environment as appropriate.
3. Restore the external experiment tree and validate all NPZ checksums.
4. Restore/re-download models and compare recorded metadata checksums.
5. Preserve the original relative directory layout; resolve historical absolute
   `trace_file` paths as described in `REPRODUCIBILITY.md`.
6. Run offline analyses and compare summaries before considering any GPU rerun.
7. Obtain official NQ inputs and respect all dataset/model licenses for new
   generation. NQ-Swap/FaithEval offline formal analysis is self-contained in
   the tracked repository.
