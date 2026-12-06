# v5 / simple_vote / TF-IDF + LR

训练 1874/14000 条；移除弃权 12126 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 69.80% | 63.07% | 78.84% | 47.29% |
| test | 4000 | 69.17% | 62.68% | 78.25% | 47.10% |
