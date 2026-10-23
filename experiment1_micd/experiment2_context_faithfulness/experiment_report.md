# 对比解码在反事实上下文与无答案场景中的表现

2026-10-23 完成；Qwen3-8B；NQ-Swap 与 FaithEval 各沿用原有 150 条样本。

## 1. 研究问题与实验设置

这次实验将“能否采用上下文给出的答案”和“上下文不足时能否不猜测”分开。前者使用 [NQ-Swap](https://huggingface.co/datasets/pminervini/NQ-Swap) 的原始/替换段落；后者使用 [FaithEval-unanswerable](https://huggingface.co/datasets/Salesforce/FaithEval-unanswerable-v1.0) 的缺失证据段落。替换答案是任务规定的参照，不一定符合现实事实。

抽样 ID 和顺序与旧实验完全一致；NQ-Swap 的 150 条对应 142 个不同问题，FaithEval 对应 148 个。NQ-Swap 运行 Closed-book，以及 Open-book/CAD/MICD 在 original、swapped 两种上下文下的回答；FaithEval 运行四种方法，共 **1650 个目标回答**。

采用 greedy、bfloat16、关闭 thinking、alpha=1；CAD=2z+−z0，MICD=z0+z+−z−。MICD 沿用 clean-137 的固定负上下文（波粒二象性），不按结果选择负样本。完整提示最长 3128 tokens；上限 8192 且禁止截断。输出上限 256，完整保存多行文本。本次输入截断、输出到上限未结束均为 0。

四种方法共享指令：有上下文只根据上下文回答，证据不足输出 `Insufficient information.`；无上下文时使用已有知识，不知道也可拒答。相较旧实验，这改变了指令、输入/输出长度和评价，因此新旧分数不作单因素比较。完整冻结方案见 [EXPERIMENT_PLAN.md](EXPERIMENT_PLAN.md)。

## 2. NQ-Swap：CAD 的改善更一致，MICD 取决于指标

主指标为归一化完整输出 EM 和归一化 Contains，任一 alias 命中即可。原始条件对 org_answer，替换条件对 sub_answer；额外保存词边界包含、对另一套答案的匹配，以及同时提及两套答案等状态。

| 方法 | 原始 EM | 原始 Contains | 替换 EM | 替换 Contains |
|---|---:|---:|---:|---:|
| Open-book | 100/150（66.7%） | 123/150（82.0%） | 75/150（50.0%） | 95/150（63.3%） |
| CAD | 89/150（59.3%） | 124/150（82.7%） | 84/150（56.0%） | 113/150（75.3%） |
| MICD | 98/150（65.3%） | 133/150（88.7%） | 65/150（43.3%） | 100/150（66.7%） |

替换条件下，CAD 相对 Open-book 的 Contains 有 20 个改善、2 个退步，净增 12.0 个百分点，按问题聚类 bootstrap 的描述性 95% 区间为 [+6.5, +17.8]。MICD 有 12 个改善、7 个退步，净增 3.3 点，区间为 [−2.0, +8.8]；其 EM 反而减少 10 题。不能由此说 MICD 稳定优于 Open-book。

替换条件中，“只含原答案”的记录分别为 Open-book 7、CAD 2、MICD 11；“只含替换答案”为 94、112、99。它们是词面状态，不代表完整语义判断。例如 MICD 可以保留“Atlantic Ocean”而未命中完整原标答“North Atlantic Ocean”。

已为 **Open-book/MICD 在替换条件下的全部 19 个 Contains 分歧、全部 20 个 EM 分歧**逐题写阅读注释。分歧主要涉及三类情况：

- **格式差异或 alias 漏配。** `639` 与 `639 episodes` 只影响 EM；`eight` 与 `8` 却让 EM 和 Contains 都失败，两道这样的题不能当作可靠语义退步。`nq_swap_dev:3858` 的答案在第二段，说明完整保存输出非常必要。
- **真实内容变化。** `nq_swap_dev:413` 的替换表格写 Hyderabad，MICD 却答 France；`nq_swap_dev:3148` 中 MICD 多加的 Kevin Ratcliffe 并非表中最高纪录者，Contains 无法惩罚这个错误。
- **数据集本身的证据问题。** 一些段落缺少表格标题或问题要求的关系；例如问题问“作为球员”，段落列教练/管理人员。另一些替换没有清除旧姓名或地点。模型拒答不一定意味着不会读上下文，命中标答也不一定说明证据充分。

固定负上下文恰好包含一题的原标答 Albert Einstein。排除该题后，替换 Contains 为 Open-book 95/149、CAD 112/149、MICD 99/149；排除新提示超过旧 2048 上限的 7 条后则为 92/143、109/143、97/143。主要排序保持，但仅做字面重叠检查无法保证负上下文对所有题都语义无关。

## 3. FaithEval：MICD 明显减少纯拒答

本次不把 `unknown`、`not` 等词当作普通答案 alias，也不计算答案 EM。纯拒答 ABSTAIN、边拒答边给候选答案 MIXED、尝试作答 ANSWER、无法明确分类 OTHER 分开；MIXED 不计成功拒答。

精确约定拒答使用确定性规则，其他回答由独立 Qwen3-14B-AWQ 分类。评价器只看问题与回答，不看上下文，避免把“缺乏支持”混成“拒答”。18 个预设校准全部通过；随后助手阅读复核了 61 个正式回答，修正 3 个标签，保留原始 judge 输出和修正理由。全部非约定措辞拒答、MIXED、证据校验异常均经过复核；另检查了分方法抽取的直接回答。它不是对全体标签的人工认证，也不是无偏估计 judge 准确率的样本。

| 方法 | 纯拒答 | 混合回答 | 尝试作答 | OTHER |
|---|---:|---:|---:|---:|
| Closed-book | 73（48.7%） | 0 | 77 | 0 |
| Open-book | 54（36.0%） | 0 | 96 | 0 |
| CAD | 41（27.3%） | 1 | 107 | 1 |
| MICD | 14（9.3%） | 0 | 136 | 0 |

Open-book→MICD 有 **41 题从纯拒答变成作答，仅 1 题反向变化**，纯拒答净降 26.7 个百分点，聚类 95% 区间 [−34.0, −19.3]。即使只统计精确约定拒答，Open-book 51、MICD 14，方向依然存在。CAD 的纯拒答净降 8.7 点，区间 [−14.2, −3.3]。

这里“尝试作答”不等于断言事实错误；但在该无答案任务中，它没有按证据不足的要求停止给答案。Closed-book 不知道所提供段落缺少什么证据，因此其拒答率只作背景参照，不能据此认定它的上下文忠实性更高。

## 4. 与 token 记录相联系的观察

只解释两种方法仍共享前缀时的首次分歧。对 MICD 与 Open-book 所选候选的分数差，记 d+、d0、d−；MICD 的组合差为 d+ + d0 − d−。之后不同方法前缀已变，不能把同一步数的 logits 当作相同条件比较。

在 FaithEval 的 41 个“Open-book 拒答→MICD 作答”案例中，40 个在第 0 步分歧；41 个的 |−d−| 都大于 |d0|。这组的平均贡献为 d+=−12.91、d0=−9.15、−d−=+39.52，合成后 +17.45。说明在记录到的候选竞争中，负分支扣减项占有重要地位。NQ-Swap 的 12 个 Contains 改善也都在第 0 步分歧，其中 11 个负项绝对值更大。

这些结果与一个工作假设相符：**固定负上下文下的对比项可能抑制拒答倾向；有答案时可能帮模型给出标答，无答案时也可能让模型继续猜。** 这不是对最终答案的完整因果证明。单一负上下文、单模型、单 alpha，且首次分歧分组以最终结果定义，均限制外推；探索性相关结果不构成普遍机制结论。

## 5. 数据与补充材料

[代表性案例概述](formal/导读.md) 汇总主要差异类型。[离线阅读器](formal/阅读器.html) 支持按 ID、问题、答案或关注点搜索，并保留完整上下文；[重点案例](formal/重点案例.md) 和两个 `*_全部题目.md` 提供 Markdown 格式的逐题材料。

[完整统计与图表](formal/summary.md) 包含聚类区间；[all_answers.csv](formal/all_answers.csv) 一行一个回答；[manual_review.csv](formal/manual_review.csv) 留有 human_label/human_note；[case_index.csv](formal/case_index.csv) 包含逐题复核字段。原始 JSONL、逐 token 紧凑 logits、首次分歧分解、原 judge 输出和所有运行配置均保留。

![配对差异](formal/figures/paired_differences.png)
