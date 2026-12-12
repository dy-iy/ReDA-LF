# ResCo-LF

ResCo-LF 用 Python 标注函数（LF）为无标签文本生成分类标签。两个智能体分工优化规则，一个补充遗漏的情形，另一个修正导致误标或投票冲突的规则。系统在开发集上评估修改组合，只接受能提升标注质量的更新。

规则确定后，即可在本地标注同一任务的新文本，无需再调用大模型。

## 离线复现 SMS 垃圾短信分类

仓库已包含数据和 [v8 标注函数](benchmark/SMS/versions/v8/lfs.py)。在仓库根目录运行以下命令，无需 API 密钥。重新评估和训练会更新对应版本的结果文件。

```bash
python -m pip install "langgraph==1.1.10" "snorkel==0.10.0" "scikit-learn==1.7.2" numpy joblib openai httpx python-dotenv

# 用已有规则生成多数投票和 Snorkel 两套弱标签
python benchmark/run.py --dataset SMS --version v8 --iterations 0

# 用多数投票标注的训练样本拟合 TF-IDF + 逻辑回归
python benchmark/SMS/tools/train_logistic.py --version v8 --aggregator simple_vote
```

4,571 条训练短信中，有 3,857 条通过多数投票获得标签。用这些样本训练的逻辑回归在 500 条测试短信上的 **Macro-F1 为 96.37%，准确率为 98.40%**。

[规则迭代报告](benchmark/SMS/report.md) · [逐条弱标签](benchmark/SMS/versions/v8/simple_vote/weak_labels.csv) · [逻辑回归报告](benchmark/SMS/versions/v8/simple_vote/tfidf_lr_results/report.md) · [BERT 结果](benchmark/SMS/bert_summary.md)

## 用大模型迭代规则

参照 [.env.example](.env.example) 在仓库根目录配置 `.env`，填写 DeepSeek API 密钥和模型名。以下命令从 `v1` 开始，最多迭代 4 轮，每轮最多保留 5 项修改。运行会产生 API 费用。

```bash
python benchmark/run.py --dataset SMS --version v1 --iterations 4 --max-lf-changes 5
```

## 论文结果

下表为 7 个英文文本分类任务的测试集指标，各任务等权平均。

| 弱标签聚合 | 下游分类器 | Macro-F1 | 准确率 |
| --- | --- | ---: | ---: |
| 多数投票 | TF-IDF + 逻辑回归 | 87.41% | **90.08%** |
| 多数投票 | BERT | **88.51%** | 89.78% |
| Snorkel | TF-IDF + 逻辑回归 | 85.55% | 86.58% |
| Snorkel | BERT | 86.36% | 86.88% |

## 其他实验

| 实验 | 代码与结果 |
| --- | --- |
| 消融与对照 | [单智能体](single_agent/) · [合并两个智能体](joint_agent/README.md) · [移除残差引导](no_residual/README.md) · [移除集合级选择](no_set_level_selection/README.md) |
| 开发集规模 | [50 条](dev50/README.md) · [100 条](dev100/README.md) · [200 条](dev200/README.md) |
| 鲁棒性与迁移 | [输入扰动](robustness/robustness_summary.md) · [SMS → YouTube](SMS_to_YouTube/README.md) · [YouTube → SMS](YouTube_to_SMS/README.md) |
