# v3 / simple_vote / TF-IDF + LR

训练 14541/30400 条；移除弃权 15859 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 85.39% | 85.13% | 83.17% | 87.10% |
| test | 3800 | 87.18% | 86.89% | 84.91% | 88.86% |
