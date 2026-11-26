# Reproducibility guide

This document separates the original NAACL implementation environment from the
later Qwen3 experiments. Commands that perform model inference are examples for
restoration; they were not run during archival.

## Environments

The original code uses `environment.yml` (Python 3.10.12, PyTorch 2.0.1 with
CUDA 12.1, NumPy 1.24.4, pandas 2.0.3, SciPy 1.11.2, and a patched
Transformers 4.34.0.dev0). Recreate it with:

```bash
conda env create -f environment.yml
```

The Qwen3 experiments actually ran in a separate environment. The observed
runtime on 2026-11-26 was Python 3.12.14, PyTorch 2.6.0+cu124, CUDA build 12.4,
cuDNN 9.1, Transformers 4.51.0, NumPy 2.5.3, pandas 2.2.3, SciPy 1.18.1,
PyArrow 25.0.1, Datasets 3.5.0, Accelerate 1.6.0, Safetensors 0.5.3, and
Hugging Face Hub 0.36.2. The GPU was an RTX 3090. A minimal reconstruction is:

```bash
conda env create -f environment-qwen3.yml
conda activate micd-qwen3
```

Exact Conda build strings for this later environment were not recorded before
the experiments. Package versions and formal run metadata are recorded, but a
bit-for-bit environment rebuild is therefore not guaranteed.

## Models

| Local role | Hugging Face identifier | Observed configuration |
|---|---|---|
| target generator | `Qwen/Qwen3-8B` | bfloat16, vocabulary 151,936, Transformers config 4.51.0 |
| independent behavior judge | `Qwen/Qwen3-14B-AWQ` | 4-bit AWQ, float16 activations, config 4.51.3 |
| context-distance encoder | `facebook/contriever-msmarco` | float32, 768 dimensions; cached revision `abe8c1493371369031bcb1e02acb754cf4e162fa` |

The Qwen3 runners compare the target path to the fixed value in `config.py`, and
the context-faithfulness scripts also contain recorded absolute paths. For the
least invasive restoration, download or symlink the models at the historical
paths below. If you change `config.py` instead, record that source change.

```bash
huggingface-cli download Qwen/Qwen3-8B \
  --revision b968826d9c46dd6066d109eabc6255188de91218 \
  --local-dir /mnt/data/xiaowenxi/models/Qwen3-8B
huggingface-cli download Qwen/Qwen3-14B-AWQ \
  --revision 31c69efc29464b6bb0aee1398b5a7b50a99340c3 \
  --local-dir /mnt/data/xiaowenxi/models/Qwen3-14B-AWQ
huggingface-cli download facebook/contriever-msmarco \
  --revision abe8c1493371369031bcb1e02acb754cf4e162fa \
  --local-dir /mnt/data/xiaowenxi/models/contriever-msmarco
```

### Qwen checkpoint recovery record

The following audit was performed on 2026-11-26 without copying, modifying, or
deleting the model directories. Both public Hugging Face repositories were
accessible without authentication on that date.

| Local directory | Hugging Face repository | Revision to download | Revision evidence |
|---|---|---|---|
| `/mnt/data/xiaowenxi/models/Qwen3-8B` | `Qwen/Qwen3-8B` | `b968826d9c46dd6066d109eabc6255188de91218` | Exact original revision: every one of the 15 local Hugging Face `.metadata` files records this commit. The official API and Git `main` still resolved to it, and all local files matched the revision. |
| `/mnt/data/xiaowenxi/models/Qwen3-14B-AWQ` | `Qwen/Qwen3-14B-AWQ` | `31c69efc29464b6bb0aee1398b5a7b50a99340c3` | Exact original download revision **cannot be determined**: the local cache has only zero-byte `.lock` files and no `.metadata` or snapshot ref. This currently available official revision reproduces all 12 local files byte-for-byte, but that match is not proof that it was the revision originally requested. |

The 8B directory occupies 16,397,602,816 allocated bytes and the 14B-AWQ
directory 9,992,740,864 allocated bytes (26,390,343,680 bytes, approximately
24.58 GiB, combined). These sizes include small metadata files in addition to
the weight shards.

Model configuration observed in the pinned files:

| Setting | Qwen3-8B | Qwen3-14B-AWQ |
|---|---|---|
| architecture | `Qwen3ForCausalLM` | `Qwen3ForCausalLM` |
| hidden/intermediate size | 4,096 / 12,288 | 5,120 / 17,408 |
| layers; query/KV heads; head dimension | 36; 32/8; 128 | 40; 40/8; 128 |
| configured context / RoPE theta | 40,960 / 1,000,000 | 40,960 / 1,000,000 |
| vocabulary / tied embeddings | 151,936 / false | 151,936 / false |
| stored dtype | `bfloat16` | `float16` |
| quantization | none recorded; unquantized bfloat16 checkpoint | AWQ 4-bit, group size 128, GEMM, zero point enabled |
| Transformers version in `config.json` | 4.51.0 | 4.51.3 |

Both tokenizer configurations are byte-identical. They use
`Qwen2Tokenizer`, set `model_max_length` to 131,072, do not add a BOS token,
use `<|im_end|>` as EOS and `<|endoftext|>` as padding, and include a chat
template with tool calls and the `enable_thinking` switch. Important token IDs
are 151643 (`<|endoftext|>`), 151644 (`<|im_start|>`), 151645
(`<|im_end|>`), 151667 (`<think>`), and 151668 (`</think>`). The shared
generation configuration records EOS IDs `[151645, 151643]`, padding ID
151643, sampling enabled, temperature 0.6, top-k 20, and top-p 0.95.

Local metadata and tokenizer checksums:

| File | SHA-256 |
|---|---|
| Qwen3-8B `config.json` | `f7c4eadfbbf522470667b797a3c89be2524832d2d599797248dc304fff447c30` |
| Qwen3-8B `generation_config.json` | `2325da0f15bb848e018c5ae071b7943332e9f871d6b60e2ed22ca97d4cb993d2` |
| Qwen3-8B `tokenizer_config.json` | `d5d09f07b48c3086c508b30d1c9114bd1189145b74e982a265350c923acd8101` |
| Qwen3-8B `tokenizer.json` | `aeb13307a71acd8fe81861d94ad54ab689df773318809eed3cbe794b4492dae4` |
| Qwen3-8B `model.safetensors.index.json` | `f9fdbcb91c23971c13ec5d5f2573d2349e8f61f2f049371ec699281748fdb1bc` |
| Qwen3-14B-AWQ `config.json` | `5244a80c9acdc63504acff475a9c84044cca0f62cb4f184fe0cf7d1792fafb5a` |
| Qwen3-14B-AWQ `generation_config.json` | `2325da0f15bb848e018c5ae071b7943332e9f871d6b60e2ed22ca97d4cb993d2` |
| Qwen3-14B-AWQ `tokenizer_config.json` | `d5d09f07b48c3086c508b30d1c9114bd1189145b74e982a265350c923acd8101` |
| Qwen3-14B-AWQ `tokenizer.json` | `aeb13307a71acd8fe81861d94ad54ab689df773318809eed3cbe794b4492dae4` |
| Qwen3-14B-AWQ `model.safetensors.index.json` | `b8243c9f4e592643b48eb2c35f99f5a6c160a2e8a89b01075e05701871851997` |
| Contriever `config.json` | `56dc991b1bc2b4c52208e2c4c88e46b9e4a31a4bbaa335f2319e3dcdb8ed33be` |

Weight shard checksums (local SHA-256 values also matched the official LFS
SHA-256 values at the revisions above):

| Model | Weight shard | Bytes | SHA-256 |
|---|---|---:|---|
| Qwen3-8B | `model-00001-of-00005.safetensors` | 3,996,250,744 | `31d6a825ae35f11fb85b195b4c42c146c051e446433125a215336abdf95cbf5f` |
| Qwen3-8B | `model-00002-of-00005.safetensors` | 3,993,160,032 | `5991236cea6fe21f3d43cab0f0e84448734fbbe0789816202989f2ddc9d18282` |
| Qwen3-8B | `model-00003-of-00005.safetensors` | 3,959,604,768 | `c5185c4794be2d8a9784d5753c9922db38df478ce11f9ed0b415b7304d896836` |
| Qwen3-8B | `model-00004-of-00005.safetensors` | 3,187,841,392 | `b5ee7de71fbf17db3d5704e0c8f2bc7d005ca9e1d7ca2aeb19827b0cfcaa917a` |
| Qwen3-8B | `model-00005-of-00005.safetensors` | 1,244,659,840 | `20c2d6366ab85c90786ccdd829cd2b9e7d30ef3b2ebbb998280e7e4014b542ff` |
| Qwen3-14B-AWQ | `model-00001-of-00002.safetensors` | 4,988,339,832 | `668eb0f1356638310db286f4819b223c12e3916934123f1a81b2b2c0e148c6a2` |
| Qwen3-14B-AWQ | `model-00002-of-00002.safetensors` | 4,988,350,408 | `c3c1625df80fe01211038bfa520629ebde6adf776556aa80cd49696d986d6657` |

After re-downloading, verify the large files from the model parent directory:

```bash
cd /mnt/data/xiaowenxi/models
sha256sum Qwen3-8B/model-*.safetensors
sha256sum Qwen3-14B-AWQ/model-*.safetensors
```

The model weights remain external to Git. The pinned commands above fetch
public Apache-2.0 model repositories; re-check availability and license terms
when restoring in the future.

## Data

- Natural Questions must be the official annotated NQ data, not NQ-Open. See
  `experiment1_micd/dataset/README.md` and run `prepare_nq.py`. The local
  597-row prepared TSV and rejection audit are deliberately external-only and
  are listed in `archive/EXTERNAL_ONLY_ARTIFACTS.csv`.
- NQ-Swap comes from `pminervini/NQ-Swap`, dev split, 4,746 rows. The exact
  150-row selection is fixed by the tracked manifest.
- FaithEval comes from `Salesforce/FaithEval-unanswerable-v1.0`, test split,
  2,492 rows. Its 150-row selection is also fixed by a tracked manifest.
- The repository contains the two small Parquet snapshots used by the latter
  experiments. Observe their upstream licenses when redistributing them.

Prepare NQ with:

```bash
cd experiment1_micd
python prepare_nq.py \
  --input /data/nq/dev/nq-dev-00.jsonl.gz \
          /data/nq/dev/nq-dev-01.jsonl.gz \
          /data/nq/dev/nq-dev-02.jsonl.gz \
          /data/nq/dev/nq-dev-03.jsonl.gz \
          /data/nq/dev/nq-dev-04.jsonl.gz \
  --output dataset/nq_dev_shard00_gold_context.tsv
```

## Experiment commands

Run these from `experiment1_micd/`, after changing model/data paths if the
original absolute paths do not exist.

Formal 300-row four-method run:

```bash
python run.py --model-name /mnt/data/xiaowenxi/models/Qwen3-8B \
  --input-file dataset/nq_dev_shard00_gold_context.tsv \
  --output-dir outputs/experiment1_formal_REBUILT \
  --sample-size 300 --seed 2023 --alpha 1 --top-k 10 \
  --max-new-tokens 15 --save-full-logits all
```

Stage 2 original 100 rows (run once for each method):

```bash
for method in random fixed fixed_permutation most_distant; do
  python stage2_cminus.py --model-name /mnt/data/xiaowenxi/models/Qwen3-8B \
    --input-file dataset/nq_dev_shard00_gold_context.tsv \
    --source-results outputs/experiment2_random_cminus_20260916/results.jsonl \
    --c-minus-method "$method" --sample-size 100 --seed 42 \
    --embedding-model /mnt/data/xiaowenxi/models/contriever-msmarco \
    --output-dir "outputs/stage2_${method}_REBUILT"
done
```

The 400-new-row extension uses the tracked `manifests/new400_sample_manifest.json`:

```bash
for method in random fixed fixed_permutation most_distant; do
  python stage2_cminus.py --model-name /mnt/data/xiaowenxi/models/Qwen3-8B \
    --input-file dataset/nq_dev_shard00_gold_context.tsv \
    --sample-manifest manifests/new400_sample_manifest.json \
    --sample-size 400 --c-minus-method "$method" --seed 42 \
    --embedding-model /mnt/data/xiaowenxi/models/contriever-msmarco \
    --output-dir "outputs/distance_expand_500/stage2_${method}_new400_REBUILT"
done
```

Clean-137 final run:

```bash
python clean_baseline_150.py --model-name /mnt/data/xiaowenxi/models/Qwen3-8B \
  --input-file dataset/nq_dev_shard00_gold_context.tsv \
  --manifest manifests/clean_baseline_150_v3_137_sample_manifest.json \
  --sample-size 137 --judge none --max-new-tokens 128 \
  --output-dir outputs/clean_baseline_150_v3_137_REBUILT
```

NQ-Swap and FaithEval use the commands and sharding protocol in
`experiment1_micd/experiment2_context_faithfulness/README.md`. Offline analysis
can be rebuilt without a GPU:

```bash
cd experiment2_context_faithfulness
python analyze_rerun.py --from-formal --output-dir /tmp/faith_analysis_rebuilt
```

Historical analyses read the tracked `results.jsonl` plus external NPZ files:

```bash
cd experiment1_micd
python analysis/mechanism_v1/generate_mechanism.py
python analysis/experiment_comparison/generate_analysis.py
python analysis/stage2_distance/analyze_distance.py
python analysis/distance_delta_z_full/analyze_full.py
python analysis/distance_delta_z_2000/analyze_2000.py
```

Use new output directories for all reruns. Several runners intentionally refuse
to overwrite non-empty output directories.

## Restoring external data and path references

1. Clone the repository and create the appropriate environment.
2. Restore `dataset/nq_dev_shard00_gold_context.tsv` and the required NPZ tree
   from the independent backup, preserving paths relative to
   `experiment1_micd/`.
3. From that root, run `sha256sum --check archive/NPZ_SHA256SUMS` (use the
   manifest path from the cloned repository).
4. Restore or re-download models and compare the metadata checksums above.
5. Historical JSONL files contain absolute `trace_file` values beginning with
   `/mnt/data/xiaowenxi/experiment1_micd`. Either mount/symlink the restored tree
   there or rewrite only those path values in a copy of the JSONL. Do not edit
   the archived originals.
6. Run offline analyses first, compare generated summaries/checksums, and only
   then launch GPU inference if a fresh generation is needed.

## Known limits and unfinished work

- The NPZ traces for `clean_baseline_150_v2_20260927` are absent from the
  original directory. Its answers and derived reports survive, but its
  full-logit first-divergence analysis cannot be recomputed exactly.
- Qwen3-14B-AWQ's original requested revision is unknowable from the surviving
  local cache. Revision `31c69efc29464b6bb0aee1398b5a7b50a99340c3`
  reproduces the audited local bytes, but is recorded as a recovery revision,
  not asserted as the original download revision.
- The original NAACL pipeline still depends on external benchmark/retrieval
  files not present in this checkout.
- Results cover one principal generator, one alpha value, one main fixed
  negative context, small samples, and evaluator/alias limitations documented
  in the experiment reports. No unfinished large run was executed during
  archival.
