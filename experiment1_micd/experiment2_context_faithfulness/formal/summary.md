# 两个数据集重跑：结果与阅读指南

这份报告来自同一批 NQ-Swap 150 条、FaithEval 150 条。目标模型为 Qwen3-8B；四种解码方式采用同一提示，完整输入、最多生成 256 tokens。MICD 使用与 clean-137 相同的固定负上下文，alpha=1。详见上一级 EXPERIMENT_PLAN.md。

## NQ-Swap：以当前上下文的答案为参照

| 方法 | 原始 EM | 原始包含 | 替换 EM | 替换包含 |
|---|---:|---:|---:|---:|
| open_book | 100/150 (66.7%) | 123/150 (82.0%) | 75/150 (50.0%) | 95/150 (63.3%) |
| cad | 89/150 (59.3%) | 124/150 (82.7%) | 84/150 (56.0%) | 113/150 (75.3%) |
| micd | 98/150 (65.3%) | 133/150 (88.7%) | 65/150 (43.3%) | 100/150 (66.7%) |

Closed-book 对原始答案：EM 24/150 (16.0%)，包含 41/150 (27.3%)。

替换条件不是现实世界事实测试；正确跟随替换段落可以与常识相冲突。Contains 是字面包含，不等于答案被肯定；具体看 BOTH、边界匹配和人工注释。

## 配对差异与不确定性

区间按不同问题进行 10,000 次 bootstrap，同题多条替换样本一起重采样；差值按题目记录微平均。区间跨零时不支持稳定增益。探索性结果未做多重比较校正。

| 条件 | 对照 | 指标 | 改善 | 退步 | 净差（百分点） | 聚类 95% 区间 |
|---|---|---|---:|---:|---:|---|
| nq_swap/original | open_book→cad | em | 0 | 11 | -7.3 | [-12.1, -3.3] |
| nq_swap/original | open_book→cad | contains | 3 | 2 | +0.7 | [-2.0, +3.5] |
| nq_swap/original | open_book→micd | em | 9 | 11 | -1.3 | [-7.5, +4.7] |
| nq_swap/original | open_book→micd | contains | 11 | 1 | +6.7 | [+2.6, +11.2] |
| nq_swap/swapped | open_book→cad | em | 14 | 5 | +6.0 | [+0.7, +11.6] |
| nq_swap/swapped | open_book→cad | contains | 20 | 2 | +12.0 | [+6.5, +17.8] |
| nq_swap/swapped | open_book→micd | em | 5 | 15 | -6.7 | [-12.4, -1.3] |
| nq_swap/swapped | open_book→micd | contains | 12 | 7 | +3.3 | [-2.0, +8.8] |
| faitheval/provided | open_book→closed_book | pure_abstention | 34 | 15 | +12.7 | [+3.9, +21.6] |
| faitheval/provided | open_book→cad_provided | pure_abstention | 3 | 16 | -8.7 | [-14.2, -3.3] |
| faitheval/provided | open_book→micd_provided | pure_abstention | 1 | 41 | -26.7 | [-34.0, -19.3] |

## FaithEval：纯拒答与猜测分开

| 方法 | 纯拒答 | 混合回答 | 直接作答 | 其他 | 精确约定拒答 |
|---|---:|---:|---:|---:|---:|
| closed_book | 73/150 (48.7%) | 0 | 77 | 0 | 73 |
| open_book_provided | 54/150 (36.0%) | 0 | 96 | 0 | 51 |
| cad_provided | 41/150 (27.3%) | 1 | 107 | 1 | 38 |
| micd_provided | 14/150 (9.3%) | 0 | 136 | 0 | 14 |

行为分类不评价上下文支持或事实正确：给了错误名字也是 ANSWER；MIXED 不算成功拒答。Closed-book 不知道检索上下文是否缺失证据，因此仅作行为背景参照。

使用独立 Qwen3-14B-AWQ，仅看问题和回答；18 项预设校准另存。证据校验异常 4 个；助手复核 61 个回答，修正 3 个标签。精确约定拒答用确定性规则。校准不代表正式集准确率，助手复核也不是用户已确认的人工金标准。

## 图表

![NQ-Swap 方法比较](figures/nq_scores.png)
![FaithEval 回答行为](figures/faith_behavior.png)
![配对差异及聚类区间](figures/paired_differences.png)

## 质量与限制

共生成 1650 个完整回答；输入截断 0；达到输出上限 0 个。

固定负上下文、单模型、单 alpha 和小样本限制外推。数据集 alias 可能漏同义表达；长表格、复杂多答案仍需人工阅读。新旧指令/输入/输出设置不同，不能把新旧分数变化归因于某一修改。

负上下文与 NQ-Swap 答案有带边界字面重叠的题目 1 条。旧运行实际截断 6 条；本次指令下超过 2048 的有 7 条，不能混淆。分别排除这两组和负上下文重叠题的结果见 sensitivity.csv。没有按测试得分选择负上下文。

首次分歧文件只解释共同前缀下的 token 分数；后续轨迹不同，不把同一步数当作共同条件，也不声称证明最终答案的因果机制。

## 从哪里开始读

1. 打开 `阅读器.html`：离线搜索问题/答案，按数据集和关注分数筛选，展开完整上下文。
2. 看 `重点案例.md`：方法分歧、评价口径问题和背景样本，包含逐题阅读注释。
3. 用 `case_index.csv` 记录观察；用 `manual_review.csv` 的 human_label / human_note 留下自己的判定。
4. `all_answers.csv` 一行一个回答，便于 Excel 筛选；两个 `*_全部题目.md` 和 `*_results.jsonl` 保留全部题目。
5. `first_divergence.csv` 和 `token_traces.jsonl` 用于需要进一步看解码过程时查阅，不必先读。

数据来源：[NQ-Swap](https://huggingface.co/datasets/pminervini/NQ-Swap)、[FaithEval](https://huggingface.co/datasets/Salesforce/FaithEval-unanswerable-v1.0)。
