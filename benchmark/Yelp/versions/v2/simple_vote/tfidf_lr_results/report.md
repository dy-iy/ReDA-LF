# v2 / simple_vote / TF-IDF + LR

训练 13587/30400 条；移除弃权 16813 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 83.68% | 83.30% | 80.76% | 85.84% |
| test | 3800 | 84.87% | 84.40% | 81.68% | 87.11% |
