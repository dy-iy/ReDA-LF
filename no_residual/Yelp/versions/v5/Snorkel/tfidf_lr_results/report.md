# v5 / Snorkel / TF-IDF + LR

训练 19680/30400 条；移除弃权 10720 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 83.16% | 82.82% | 80.40% | 85.23% |
| test | 3800 | 84.66% | 84.25% | 81.70% | 86.80% |
