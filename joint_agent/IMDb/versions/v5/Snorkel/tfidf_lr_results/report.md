# v5 / Snorkel / TF-IDF + LR

训练 10250/20000 条；移除弃权 9750 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 83.68% | 83.53% | 81.93% | 85.12% |
| test | 2500 | 83.32% | 83.14% | 81.38% | 84.90% |
