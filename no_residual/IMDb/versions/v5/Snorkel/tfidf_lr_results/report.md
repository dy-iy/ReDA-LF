# v5 / Snorkel / TF-IDF + LR

训练 9990/20000 条；移除弃权 10010 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 85.88% | 85.83% | 86.69% | 84.96% |
| test | 2500 | 84.52% | 84.47% | 85.31% | 83.64% |
