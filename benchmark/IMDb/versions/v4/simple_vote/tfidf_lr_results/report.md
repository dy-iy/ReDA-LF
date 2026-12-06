# v4 / simple_vote / TF-IDF + LR

训练 14265/20000 条；移除弃权 5735 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 87.72% | 87.71% | 88.07% | 87.35% |
| test | 2500 | 86.32% | 86.31% | 86.66% | 85.96% |
