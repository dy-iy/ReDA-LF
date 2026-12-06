# v3 / simple_vote / TF-IDF + LR

训练 11439/20000 条；移除弃权 8561 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 84.32% | 84.17% | 82.62% | 85.71% |
| test | 2500 | 83.64% | 83.46% | 81.72% | 85.20% |
