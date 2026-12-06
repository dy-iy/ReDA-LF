# v7 / simple_vote / TF-IDF + LR

训练 5715/14000 条；移除弃权 8285 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 78.55% | 63.47% | 86.94% | 40.00% |
| test | 4000 | 78.05% | 63.45% | 86.55% | 40.35% |
