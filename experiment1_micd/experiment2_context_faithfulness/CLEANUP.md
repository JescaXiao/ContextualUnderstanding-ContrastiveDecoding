# 旧实验清理与当前版本说明

2026-10-23，按用户要求，以已经完成的新实验替换 NQ-Swap、FaithEval 的旧实验。本次是文件整理和文档补充，没有重新运行模型，也没有改动正式回答或评分。

## 删除范围

- `/mnt/data/xiaowenxi/archive/context_faithfulness_before_rerun_20261023_093217`：此前替换旧实验时留下的归档，现已删除，不再作为可恢复备份。
- 本目录 `rerun_work/`：生成分片、处理中间文件及重复发布文件。正式答案、原始 judge、token 记录已完整保存在 `formal/`。
- 本目录 `smoke/`、`__pycache__/`、`dataset_inspection.json`：试跑产物、Python 缓存和旧数据检查文件。
- `formal/reproducibility/logs/` 中的 `analysis.log`、`calibration.log`、`judge.log`、`judge_batch.log`：重复统计输出、失败启动或未完成的中间日志。保留四个生成日志、完成评价的 `judge_resume.log` 和简短试跑日志；已解决的问题仍记在 `formal/run_metadata.json`。

以上共删除 67 个文件、12,164,080 字节（约 11.6 MiB）。逐项路径、文件数、大小和保留文件哈希见 [cleanup_record.json](cleanup_record.json)。没有清理其他实验或 clean-137 的分析。

## 保留内容与维护入口

`datasets/` 保留本地原始数据，`manifests/` 保留原有两份 150 条抽样清单及旧截断审计。旧截断审计用于敏感性分析，仍有用途，因此保留。

`formal/` 是唯一正式结果入口，含 300 条题目记录、1650 个完整回答、600 条原始行为评价、1650 条方法级 token 轨迹及统计、案例和阅读器。可编辑的 `manual_review.csv` 原样保留。

根目录的三个 Python 脚本为当前运行入口；`formal/reproducibility/` 中的代码和方案是当次执行快照，保持原样用于审计。快照中出现当时工作路径不代表这些临时目录仍存在，也不要直接从快照目录启动实验。执行快照的源码哈希与当前维护代码的哈希含义不同。

已从当前配置和完成标记中移除旧归档入口。README 补充数据、公式、提示、参数、评价口径、结果、局限和复现命令；DATA_FORMAT.md 说明原始文件字段、索引和人工复核方式；EXPERIMENT_PLAN.md 同步当前保留策略。

## 清理后的核验

分析器新增 `--from-formal --output-dir ...`，直接读取正式结果，避免依赖已删除的分片。输出必须使用另一目录，禁止直接写入 `formal/`。

清理后重新执行离线分析，核对生成的 `metrics_summary.json` 与正式文件的 JSON 内容完全一致。另对 44 个保留文件做清理前后 SHA-256 比较，覆盖原始数据、抽样清单、正式回答、原 judge、token 记录、评分、CSV 和源码快照；这些文件全部未变。正式目录的校验清单已按实际保留文件重新生成。

核验结果和当前分析代码哈希记录在 `cleanup_record.json`。复现命令见 [README.md](README.md)，本次核验产生的临时副本已删除。
