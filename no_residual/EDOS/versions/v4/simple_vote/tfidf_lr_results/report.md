# v4 / simple_vote / TF-IDF + LR

训练 2383/14000 条；移除弃权 11617 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 59.20% | 56.66% | 67.15% | 46.17% |
| test | 4000 | 58.23% | 55.89% | 66.04% | 45.73% |
