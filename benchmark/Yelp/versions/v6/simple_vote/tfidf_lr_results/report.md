# v6 / simple_vote / TF-IDF + LR

训练 19872/30400 条；移除弃权 10528 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 89.53% | 89.48% | 88.74% | 90.21% |
| test | 3800 | 91.37% | 91.29% | 90.45% | 92.13% |
