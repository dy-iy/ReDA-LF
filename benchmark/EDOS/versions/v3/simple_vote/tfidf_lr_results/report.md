# v3 / simple_vote / TF-IDF + LR

训练 2698/14000 条；移除弃权 11302 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 61.60% | 58.60% | 69.74% | 47.47% |
| test | 4000 | 59.75% | 56.78% | 68.11% | 45.46% |
