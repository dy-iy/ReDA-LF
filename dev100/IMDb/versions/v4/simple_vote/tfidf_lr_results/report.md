# v4 / simple_vote / TF-IDF + LR

训练 12071/20000 条；移除弃权 7929 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 100 | 86.00% | 85.91% | 84.78% | 87.04% |
| test | 2500 | 82.88% | 82.58% | 80.29% | 84.87% |
