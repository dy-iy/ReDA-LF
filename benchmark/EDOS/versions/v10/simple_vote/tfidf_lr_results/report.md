# v10 / simple_vote / TF-IDF + LR

训练 6462/14000 条；移除弃权 7538 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 79.55% | 62.48% | 87.79% | 37.17% |
| test | 4000 | 79.35% | 62.98% | 87.60% | 38.36% |
