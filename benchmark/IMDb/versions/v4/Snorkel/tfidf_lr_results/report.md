# v4 / Snorkel / TF-IDF + LR

训练 15246/20000 条；移除弃权 4754 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 85.96% | 85.88% | 86.95% | 84.81% |
| test | 2500 | 85.32% | 85.26% | 86.18% | 84.35% |
