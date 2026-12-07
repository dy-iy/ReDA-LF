# v5 / simple_vote / TF-IDF + LR

训练 11106/20000 条；移除弃权 8894 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 87.00% | 86.94% | 86.07% | 87.81% |
| test | 2500 | 84.72% | 84.58% | 83.11% | 86.05% |
