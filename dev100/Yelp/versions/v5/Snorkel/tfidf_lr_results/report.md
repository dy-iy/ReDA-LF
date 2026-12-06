# v5 / Snorkel / TF-IDF + LR

训练 21357/30400 条；移除弃权 9043 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 100 | 84.00% | 83.90% | 82.61% | 85.19% |
| test | 3800 | 90.16% | 90.00% | 88.77% | 91.24% |
