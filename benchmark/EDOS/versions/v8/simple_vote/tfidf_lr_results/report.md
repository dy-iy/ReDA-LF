# v8 / simple_vote / TF-IDF + LR

训练 5633/14000 条；移除弃权 8367 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 78.20% | 64.23% | 86.58% | 41.87% |
| test | 4000 | 77.55% | 63.89% | 86.10% | 41.69% |
