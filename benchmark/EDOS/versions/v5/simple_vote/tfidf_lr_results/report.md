# v5 / simple_vote / TF-IDF + LR

训练 3490/14000 条；移除弃权 10510 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 73.65% | 62.31% | 82.98% | 41.64% |
| test | 4000 | 74.75% | 64.41% | 83.59% | 45.23% |
