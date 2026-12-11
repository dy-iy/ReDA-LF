# v5 / Snorkel / TF-IDF + LR

训练 8183/14000 条；移除弃权 5817 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 79.50% | 60.24% | 87.91% | 32.57% |
| test | 4000 | 80.58% | 63.84% | 88.44% | 39.25% |
