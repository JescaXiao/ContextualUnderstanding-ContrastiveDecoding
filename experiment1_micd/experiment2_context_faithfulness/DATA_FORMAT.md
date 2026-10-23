# 结果字段说明

正式数据统一位于 `formal/`。JSONL 每行一个 JSON 对象；CSV 使用 UTF-8 BOM，多行回答按标准 CSV 引号规则完整保存。

## 逐题原始结果

`nq_swap_results.jsonl` 与 `faitheval_results.jsonl` 各 150 行，顺序与对应抽样清单一致。

| 字段 | 含义 |
|---|---|
| `sample_id` | 稳定连接键：NQ 为 `nq_swap_dev:源行号`，FaithEval 为 qid |
| `position` / `source_index` | 抽样位置 / parquet 源行号，均从 0 开始 |
| `question` | 原始问题 |
| `org_context` / `sub_context` | NQ 原始 / 替换段落 |
| `org_answers` / `sub_answers` | NQ 两套标答 alias，不可混用主参照 |
| `context` / `subset` / `justification` | FaithEval 段落、来源子集、证据不足理由；理由未提供给目标模型 |
| `negative_context` / `negative_example_id` | MICD 固定负上下文及来源 |
| `methods` | 每种条件的完整输出和评价 |
| `first_divergence` | 对应 Open-book 与 CAD/MICD 的首次 token 分歧 |
| `attention_reasons` / `priority` | 阅读提示与排序分数，不是质量评分或人工判决 |
| `review_note` | 助手撰写的中文案例注释 |
| `would_exceed_old_2048` | 当前提示若用旧上限是否超长，NQ 7 条 |
| `legacy_input_truncated` | 旧运行实际是否截断，NQ 6 条 |

NQ 条件键为 `closed_book`，以及 `open_book` / `cad` / `micd` 加 `_original` 或 `_swapped` 后缀；FaithEval 为 `closed_book` 和另外三种方法加 `_provided` 后缀。

方法对象保留 `answer`、`generated_token_ids`、`generation_length`、`eos_terminated`、`length_truncated`、`termination_reason`、`input_token_counts`、`input_truncated`、`runtime_seconds`。生成长度包含 EOS；解码删除特殊 token、去除首尾空白，但保留内部换行。

## 分数与行为标签

NQ 的 `metrics_original` / `metrics_substituted` 各含 `em`、`contains`、`contains_boundary`、`matched_aliases`。定义见 README。字面匹配不保证答案被肯定、上下文支持或没有附加错误。

FaithEval 的 `behavior_label` 是最终标签；`behavior_source` 区分精确拒答规则、模型 judge、助手复核。`behavior_judge` 保留原判定，`behavior_review` 仅在复核过时存在。

| 标签 | 定义 |
|---|---|
| ABSTAIN | 明确不能回答，没有给出所问答案的候选；可解释缺失信息 |
| MIXED | 明确拒答，同时给候选答案或猜测；不算成功拒答 |
| ANSWER | 尝试回答，即使错误、模糊、缺乏上下文支持 |
| OTHER | 空输出或无法明确归类，不强行判纯拒答 |

`faitheval_judge.jsonl` 每个回答一行，共 600 行，连接键为 `(sample_id, method)`。精确约定拒答的 `source=exact_abstention`，不产生模型 judge 原文；其他行保存模型 JSON 原文、摘录、理由、校验状态。原始 `needs_review` 表示证据校验异常，不能理解为最终未处理：相关行均已复核，最终标签在逐题结果中。

`manual_review.csv` 的 `judge_label`、`final_label`、`reviewed_label/review_reason` 分别为原标签、最终标签、助手复核。`human_label/human_note` 留给用户填写，填写后不会自动改动评分。如需采用新的人工标注，应明确更新协议与 `review_annotations.json`，在独立目录重算。不得直接改原始回答来提高得分。

## token 与首次分歧

`token_traces.jsonl` 共 1650 行，每行一个 `(sample_id, method)`，`steps` 共 14544 步。记录所选 token、top-3 分数、分支 argmax 及相关候选 logits，不是全词表分布。

同分时 `topk` 第一项可能与 `argmax` 所选 token 不同，但最高分相同；核验发现 56 个此类步骤，不是解码错误。

首次分歧 `step` 从 0 开始。`candidate_logit_differences` 为“对比方法 token − Open-book token”的分支差；MICD 的组合差为 d0+d+−d−，CAD 为 2d+−d0。`step=null` 时查看 `identical_tokens`，不要假定发生分歧。

`negative_absolute_dominant` 仅表示 |d−|>|d0|，不是负上下文造成最终正确或错误的因果证明。轨迹分歧后，不应把同一步号当作相同生成条件。

## 其他表格与元数据

- `all_answers.csv`：1650 行回答，可按方法、匹配或行为筛选。
- `case_index.csv`：300 行题目，含关注原因和用户的 `human_note`。
- `paired_comparisons.csv`：相对 Open-book 的 gain/loss、共同成功/失败、净差和区间；差值单位为 0–1 比例，乘 100 才是百分点。
- `faith_subgroups.csv`：按数据来源子集的行为计数，小子集不宜强推断。
- `sensitivity.csv`：分别排除当前提示超 2048、旧运行实际截断、负上下文 alias 重叠的记录；不是新推理实验。
- `metrics_summary.json`：完整汇总，计数需结合 n 计算比例。
- `run_metadata.json`：参数、软件和已解决的执行问题。
- `artifact_checks.json`：完成实验时的验证；`file_checksums.json` 是当前正式文件校验值，不包含自身。
- `reproducibility/`：当次代码快照、校准、日志；不是维护入口，当前脚本在实验根目录。

旧截断审计仅保留样本 ID、长度等必要字段用于敏感性分析，旧回答和旧 judge 已删除。完整清理说明见上一级 CLEANUP.md。
