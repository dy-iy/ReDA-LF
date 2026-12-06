# v4 / Snorkel / TF-IDF + LR

训练 19538/30400 条；移除弃权 10862 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 50 | 86.00% | 85.86% | 84.44% | 87.27% |
| test | 3800 | 86.61% | 86.23% | 83.95% | 88.51% |
