# v5 / Snorkel / TF-IDF + LR

训练 11372/20000 条；移除弃权 8628 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 85.76% | 85.65% | 84.43% | 86.88% |
| test | 2500 | 83.68% | 83.46% | 81.57% | 85.36% |
