# v7 / Snorkel / TF-IDF + LR

训练 21604/30400 条；移除弃权 8796 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 85.18% | 84.90% | 82.82% | 86.98% |
| test | 3800 | 86.45% | 86.13% | 84.01% | 88.24% |
