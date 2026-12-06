# v5 / simple_vote / TF-IDF + LR

训练 18753/30400 条；移除弃权 11647 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 89.32% | 89.26% | 88.49% | 90.03% |
| test | 3800 | 91.55% | 91.47% | 90.63% | 92.31% |
