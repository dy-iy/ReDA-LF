# v4 / Snorkel / TF-IDF + LR

训练 2397/14000 条；移除弃权 11603 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 76.35% | 46.40% | 86.47% | 6.34% |
| test | 4000 | 76.22% | 45.42% | 86.42% | 4.42% |
