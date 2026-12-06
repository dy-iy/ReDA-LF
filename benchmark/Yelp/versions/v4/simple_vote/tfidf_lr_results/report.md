# v4 / simple_vote / TF-IDF + LR

训练 16396/30400 条；移除弃权 14004 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 89.97% | 89.96% | 89.59% | 90.33% |
| test | 3800 | 92.37% | 92.34% | 91.84% | 92.83% |
