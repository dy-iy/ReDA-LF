# v2 / simple_vote / TF-IDF + LR

训练 10066/20000 条；移除弃权 9934 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 77.68% | 76.75% | 72.10% | 81.40% |
| test | 2500 | 78.24% | 77.34% | 72.83% | 81.85% |
