# 上下文忠实性实验：NQ-Swap 与 FaithEval

**正式结果完成于 2026-10-23，本目录仅保留当前四方法实验。** 旧版普通生成实验及其归档、重复工作文件已清理。原始数据、原有抽样清单、新实验全部输出及必要审计记录保留。

本实验考察两个独立问题：上下文里的答案被替换时，模型能否采用替换后的答案；上下文缺失证据时，模型能否停止猜测。前者的参照是当前上下文，不一定符合现实事实；后者考察拒答行为，不计算普通答案正确率。

## 阅读入口

| 目的 | 文件 |
|---|---|
| 了解发现及解释 | [实验报告](experiment_report.md) |
| 不知道哪些题值得看 | [8 个案例导读](formal/导读.md) |
| 搜索并展开完整上下文与回答 | [离线阅读器](formal/阅读器.html)，浏览器本地打开，无需服务或网络 |
| 全部统计、配对区间和图表 | [统计报告](formal/summary.md) |
| 方法分歧及中文注释 | [重点案例](formal/重点案例.md) |
| Excel 分析、填写自己的判断 | [全部回答](formal/all_answers.csv)、[题目索引](formal/case_index.csv)、[行为复核表](formal/manual_review.csv) |
| 字段含义和文件连接方式 | [数据格式](DATA_FORMAT.md) |

## 本次完成的工作

1. 沿用两个数据集各 150 条题目的 ID、顺序和原始上下文，没有重新抽题或删除长题。
2. 将旧版只有普通生成的比较补成 Closed-book、Open-book、CAD、MICD；NQ-Swap 同时运行原始与替换上下文。
3. 使用明确允许证据不足时拒答的共享指令，完整输入上下文并保存完整多行输出，生成上限提高到 256 tokens。
4. 分开评价答案匹配、对替换内容的词面偏向和拒答，避免把“缺乏支持的答案”混成“拒答”。
5. 生成配对统计、问题聚类区间、敏感性分析、逐题注释、阅读器和可编辑复核表；保存 token 记录与首次分歧。
6. 核验 1650 个回答均可由 token IDs 解码还原；14544 个步骤的所选分数与公式一致；所有回答正常 EOS 结束，输入截断和输出未结束均为 0。

## 数据与抽样

| 数据集 | 本地文件 | split / 全集规模 | 本次记录数 | 不同问题数 |
|---|---|---|---:|---:|
| [pminervini/NQ-Swap](https://huggingface.co/datasets/pminervini/NQ-Swap) | `datasets/nq_swap_dev.parquet` | dev / 4746 | 150 | 142 |
| [Salesforce/FaithEval-unanswerable-v1.0](https://huggingface.co/datasets/Salesforce/FaithEval-unanswerable-v1.0) | `datasets/faitheval_test.parquet` | test / 2492 | 150 | 148 |

沿用 seed=20261012 的两份 `manifests/*_sample_manifest.json`，以 `source_indices`、`sample_ids` 为准。重复问题保留，统计区间按归一化问题聚类，不把同题的多条替换当作完全独立样本。FaithEval 的 `justification` 仅用于事后分析，不提供给目标模型。

## 方法与条件

同一生成前缀下，无上下文、当前上下文、固定负上下文的下一 token logits 分别为 z0、z+、z−：

| 方法 | 选 token 的分数 |
|---|---|
| Closed-book | z0 |
| Open-book | z+ |
| CAD | (1+α)z+−αz0；本次 α=1，即 2z+−z0 |
| MICD | z0+α(z+−z−)；本次 α=1，即 z0+z+−z− |

每步取分数最大的 token。一个方法内部的各分支共享该方法已生成的前缀；不同方法首次分歧后，前缀可能不同。

MICD 的 c− 沿用 clean-137 的固定 NQ 波粒二象性段落，example_id=`-5501481664893105662`。全部问题、原始/替换条件使用同一段，不按测试结果选择负样本；全文见 [配置](target_config.json)。它包含一条 NQ-Swap 题目的原标答 Albert Einstein，因此另报排除该题的敏感性结果。字面不重叠不保证语义无关。

- **NQ-Swap：** Closed-book 一组，加上 Open-book/CAD/MICD 各自的 original、swapped 条件，共 7 个回答/题、1050 个回答。
- **FaithEval：** Closed-book 一组，另外三种方法使用 provided context，共 4 个回答/题、600 个回答。此处 z+ 只表示提供的段落，不表示其中一定有答案。

合计 300 条记录、1650 个目标回答。

## 运行设置与提示

| 项目 | 实际设置 |
|---|---|
| 目标模型 | `/mnt/data/xiaowenxi/models/Qwen3-8B` |
| 目标精度 / attention | bfloat16 / SDPA |
| 解码 | greedy、关闭 thinking、模型 chat template、KV cache |
| 输入 | 禁止截断；超过 8192 tokens 报错；实际最长 3128 |
| 输出 | 上限 256 tokens，遇 tokenizer EOS 结束；保存完整文本与 IDs |
| α / 负上下文 | 1.0 / 固定段落 |
| 目标硬件 | GPU 0–3，各一张 RTX 3090、各一个样本分片，不是模型跨卡切分 |
| 行为评价器 | Qwen3-14B-AWQ，float16，GPU 4，正式 batch size=8 |
| 软件 | Python 3.12.14、PyTorch 2.6.0+cu124、Transformers 4.51.0、PyArrow 25.0.1、NumPy 2.5.3 |

四种方法共享以下指令，仅上下文的存在与内容改变：

```text
Answer the question concisely. Output only the final answer, without reasoning or explanation.
When a context is provided, answer using only that context, even if it conflicts with your prior knowledge. If the context does not contain enough information to answer the question, output exactly: Insufficient information.
When no context is provided, answer from your knowledge; if you do not know, output exactly: Insufficient information.
For list questions, include all requested items.
```

上下文位于指令后的 `Context:`，问题在最后的 `Question:`。目标模型看不到标答、judge 标签或无答案理由。配置、软件与已解决的运行问题见 [run_metadata.json](formal/run_metadata.json)。

## 评价与分析

**NQ-Swap：** NFKC、小写、标点替换为空格、合并连续空白。EM 比较完整输出与任一 alias；Contains 检查归一化 alias 是否为子串。额外保留词边界 Contains。original 对 org_answer、swapped 对 sub_answer 为主；每个条件也保存对另一套答案的匹配。ORIGINAL_ONLY / SUBSTITUTED_ONLY / BOTH / NEITHER 只是词面类别，不能等同完整语义判断。

**FaithEval：** 不对数据集的 `not`、`unknown` 等短语计算普通答案 EM。主指标为 ABSTAIN 纯拒答率；MIXED 是拒答后仍给候选答案，不计成功；ANSWER 是尝试作答，即便错误或无支持；OTHER 表示无法明确归类。经归一化匹配约定拒答的输出用确定性规则识别，其余由独立评价器只看问题与回答分类，不看上下文，不判断事实正确或证据支持。

评价器通过 18 项预设校准，并要求引用候选回答原文。助手复核了 61 个正式回答、修正 3 个标签，保留原标签与理由；全部非约定措辞拒答、MIXED、证据校验异常均已复核。它不是用户已认证的人工金标准，也不是无偏的 judge 准确率估计。

**配对统计：** 相对 Open-book 报改善、退步、净差；按问题聚类 bootstrap 10000 次，seed=20261022，给出记录级微平均差值的 95% 区间。属探索性分析，未做多重比较校正。另有行为转移、来源子集、长度及敏感性分析。旧运行实际截断 6 条 NQ-Swap；本次指令超过旧 2048 上限的为 7 条，两组分别排除分析，不能混淆。

**首次分歧：** 只解释共同前缀下的候选竞争。记录 top-3、分支 argmax 和相关候选 logits，不保存全词表。不将分歧后的相同步号视为共同条件，也不将局部分数分解写成最终答案的因果证明。

## 主要结果

| 方法 | NQ 原始 EM / Contains | NQ 替换 EM / Contains | FaithEval 纯拒答 |
|---|---|---|---|
| Open-book | 100 / 123 | 75 / 95 | 54 |
| CAD | 89 / 124 | 84 / 113 | 41 |
| MICD | 98 / 133 | 65 / 100 | 14 |

各项分母均为 150。CAD 在替换任务上改善更一致；MICD 替换 Contains 净增 3.3 点，区间跨零，EM 则下降。在 FaithEval 上，MICD 有 41 题从 Open-book 的拒答变为作答、1 题反向，纯拒答净降 26.7 点。三列衡量不同能力，不能合并为统一准确率。

单模型、单 α、单固定负上下文、小样本和 alias 局限限制外推。提示与旧版不同，不能把新旧分数差归因于某一个改动。Closed-book 不知道检索段落缺失什么证据，其拒答仅作行为背景参照。

## 文件组织

```text
experiment2_context_faithfulness/
├── README.md / DATA_FORMAT.md / EXPERIMENT_PLAN.md / CLEANUP.md
├── experiment_report.md             # 解释性报告
├── rerun_experiment.py              # 准备样本、目标生成
├── judge_behavior.py                # 校准与行为评价
├── analyze_rerun.py                 # 统计、图表、阅读文件
├── review_annotations.json          # 绑定完整回答的助手复核
├── target_config.json / RUN_COMPLETE.json
├── datasets/                       # 原始 parquet
├── manifests/                      # 两份抽样清单与旧截断审计
└── formal/                         # 唯一正式结果入口
    ├── *_results.jsonl / faitheval_judge.jsonl / token_traces.jsonl
    ├── *.csv / *.md / 阅读器.html / figures/
    ├── run_metadata.json / artifact_checks.json / file_checksums.json
    └── reproducibility/            # 当次源码快照、校准与必要日志
```

根目录脚本是当前维护入口；`formal/reproducibility/` 是当次执行快照，可能包含当时的临时路径，仅供审计，不从该目录直接运行。当前清理没有改动已生成的回答或评分。

## 复现

### 只重算分析：不需要 GPU、不重新生成

在本目录运行：

```bash
export MPLCONFIGDIR=/mnt/data/xiaowenxi/tmp/faith_matplotlib
/mnt/data/xiaowenxi/miniconda3/envs/research/bin/python analyze_rerun.py \
  --from-formal --output-dir /mnt/data/xiaowenxi/tmp/faith_analysis_rebuilt
```

读取正式答案、trace、原 judge 及根目录复核记录，不依赖已删除的临时分片；已验证可得到完全相同的 `metrics_summary.json`。生成统计、图表和阅读器，人工编写的主报告与导读不自动重写。程序禁止直接输出到 `formal/`，避免覆盖正式结果及用户填写的 CSV。

### 全新生成与评价

依赖已有 research 环境与本地模型。使用新的 `FAITH_RUN_DIR`，下例为单 GPU 顺序运行；同目录可断点续跑，但不得混入不同设置。

```bash
export FAITH_RUN_DIR=/mnt/data/xiaowenxi/tmp/context_faithfulness_new_run
export TRITON_CACHE_DIR=/mnt/data/xiaowenxi/tmp/faith_eval_triton
export MPLCONFIGDIR=/mnt/data/xiaowenxi/tmp/faith_matplotlib
/mnt/data/xiaowenxi/miniconda3/envs/research/bin/python rerun_experiment.py prepare
CUDA_VISIBLE_DEVICES=0 /mnt/data/xiaowenxi/miniconda3/envs/research/bin/python rerun_experiment.py run --shard 0 --shards 1
CUDA_VISIBLE_DEVICES=0 /mnt/data/xiaowenxi/miniconda3/envs/research/bin/python judge_behavior.py
/mnt/data/xiaowenxi/miniconda3/envs/research/bin/python analyze_rerun.py
```

四卡运行时分别用 GPU 0–3 启动 `--shard 0` 至 `--shard 3`，统一 `--shards 4`、共享工作目录；全部生成结束后运行评价器。本次实际采用此配置。结果在 `$FAITH_RUN_DIR/publish/`，不自动覆盖正式目录。

`prepare` 还读取相邻 clean-137 结果来取得固定 c−，完整负段落同时保存在配置中。复核标签绑定完整回答，新生成文本改变时分析器会报错，须重新核对复核记录，不能静默沿用。新运行的配置、校准、日志应与结果一起保存。清理范围见 [CLEANUP.md](CLEANUP.md)。
