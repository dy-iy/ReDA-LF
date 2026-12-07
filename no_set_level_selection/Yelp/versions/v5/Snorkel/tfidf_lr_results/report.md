# v5 / Snorkel / TF-IDF + LR

训练 17438/30400 条；移除弃权 12962 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 86.29% | 86.08% | 84.38% | 87.78% |
| test | 3800 | 88.08% | 87.81% | 86.01% | 89.61% |
