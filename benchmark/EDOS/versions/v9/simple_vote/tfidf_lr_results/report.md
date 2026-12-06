# v9 / simple_vote / TF-IDF + LR

训练 6023/14000 条；移除弃权 7977 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 79.00% | 63.30% | 87.30% | 39.31% |
| test | 4000 | 78.20% | 62.91% | 86.72% | 39.11% |
