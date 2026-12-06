# SMS → YouTube 标注脚本泛化性分析

本目录用于评估 **SMS 最终标注脚本（`benchmark/SMS/versions/v8/lfs.py`）** 直接迁移至 **YouTube 垃圾视频评论数据集（`data/YouTube/`）** 时的跨来源泛化能力，并与 YouTube 原域脚本（`benchmark/YouTube/versions/v5`）同口径对比。

## 目录结构

- `config.json`：源域脚本路径、目标域数据集与原域参照版本配置
- `versions/v1/lfs.py`：冻结迁入的 SMS `v8` 标注脚本（34 条 LF）
- `run_transfer.py`：一键实验入口
- `tools/runner.py`：目标域投票执行、Snorkel / simple_vote 聚合与逐条 LF 跨领域迁移诊断
- `tools/train_logistic.py`：目标域同口径 TF-IDF + LR 下游训练与测试
- `tools/train_bert.py`：目标域同口径 `bert-base-cased` 下游微调适配器
- `tools/report.py`：汇总迁移结果与原域参照，生成 `report.md` 与 `summary.json`

## 运行方式

在 `d:\ResCo_LF\SMS_to_YouTube` 目录下执行：

```powershell
# 1. 运行弱标签迁移评估 + TF-IDF+LR 下游训练 + 生成对比报告 report.md
python run_transfer.py

# 2. 若需同时微调 BERT（透传参数示例）
python run_transfer.py --with-bert --bert-args --device cuda

# 3. 单独运行某一阶段
python run_transfer.py --only-weak
python run_transfer.py --only-lr
python tools/train_bert.py --version v1 --plan
python run_transfer.py --only-report
```

## 输出产物

- `report.md` / `summary.json`：可直接填入论文 5.2.4 节的主对比表及单条 LF 迁移诊断表
- `versions/v1/results/{lf_votes.csv, lf_quality.csv, transfer_meta.json}`：投票矩阵与逐条 LF 迁移表现
- `versions/v1/{simple_vote,Snorkel}/{metrics.json, report.md, weak_labels.csv}`：聚合弱标签评估
- `versions/v1/{simple_vote,Snorkel}/tfidf_lr_results/`：TF-IDF + LR 下游模型与测试集预测
- `versions/v1/{simple_vote,Snorkel}/bert_base_cased_results/`：BERT 下游模型结果（启用 `--with-bert` 时）
