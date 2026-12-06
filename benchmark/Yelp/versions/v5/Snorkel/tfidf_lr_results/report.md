# v5 / Snorkel / TF-IDF + LR

训练 19573/30400 条；移除弃权 10827 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 87.00% | 86.83% | 85.33% | 88.33% |
| test | 3800 | 88.71% | 88.51% | 86.99% | 90.03% |
