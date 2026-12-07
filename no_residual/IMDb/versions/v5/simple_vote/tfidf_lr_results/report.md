# v5 / simple_vote / TF-IDF + LR

训练 9749/20000 条；移除弃权 10251 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 86.44% | 86.41% | 87.07% | 85.75% |
| test | 2500 | 85.12% | 85.11% | 85.56% | 84.65% |
