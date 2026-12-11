# v5 / simple_vote / TF-IDF + LR

训练 10109/20000 条；移除弃权 9891 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 84.76% | 84.66% | 83.40% | 85.91% |
| test | 2500 | 84.16% | 84.02% | 82.51% | 85.53% |
