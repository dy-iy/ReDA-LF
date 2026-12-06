# v4 / simple_vote / TF-IDF + LR

训练 24690/30400 条；移除弃权 5710 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 89.68% | 89.63% | 88.86% | 90.40% |
| test | 3800 | 91.21% | 91.12% | 90.25% | 92.00% |
