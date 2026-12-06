# v4 / simple_vote / TF-IDF + LR

训练 3380/14000 条；移除弃权 10620 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 71.40% | 63.77% | 80.40% | 47.13% |
| test | 4000 | 70.40% | 62.82% | 79.61% | 46.03% |
