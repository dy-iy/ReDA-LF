# v4 / simple_vote / TF-IDF + LR

训练 18860/30400 条；移除弃权 11540 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 50 | 84.00% | 83.58% | 80.95% | 86.21% |
| test | 3800 | 84.55% | 84.01% | 81.05% | 86.96% |
