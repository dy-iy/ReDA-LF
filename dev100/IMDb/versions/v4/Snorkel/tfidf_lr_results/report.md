# v4 / Snorkel / TF-IDF + LR

训练 12490/20000 条；移除弃权 7510 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 100 | 86.00% | 85.95% | 85.11% | 86.79% |
| test | 2500 | 82.04% | 81.72% | 79.32% | 84.13% |
