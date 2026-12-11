# v4 / simple_vote / TF-IDF + LR

训练 18733/30400 条；移除弃权 11667 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 83.82% | 83.41% | 80.80% | 86.01% |
| test | 3800 | 85.18% | 84.71% | 82.01% | 87.41% |
