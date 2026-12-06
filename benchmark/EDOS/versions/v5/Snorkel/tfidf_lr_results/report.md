# v5 / Snorkel / TF-IDF + LR

训练 3656/14000 条；移除弃权 10344 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 75.80% | 43.52% | 86.22% | 0.82% |
| test | 4000 | 75.78% | 43.21% | 86.21% | 0.21% |
