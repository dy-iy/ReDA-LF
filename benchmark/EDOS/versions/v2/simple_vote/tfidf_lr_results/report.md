# v2 / simple_vote / TF-IDF + LR

训练 1685/14000 条；移除弃权 12315 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 77.40% | 59.38% | 86.43% | 32.34% |
| test | 4000 | 76.25% | 56.75% | 85.79% | 27.70% |
