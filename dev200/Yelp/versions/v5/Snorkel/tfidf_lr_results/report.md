# v5 / Snorkel / TF-IDF + LR

训练 21460/30400 条；移除弃权 8940 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 200 | 89.00% | 88.98% | 88.54% | 89.42% |
| test | 3800 | 91.79% | 91.73% | 91.01% | 92.44% |
