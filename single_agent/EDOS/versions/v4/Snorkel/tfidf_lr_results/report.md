# v4 / Snorkel / TF-IDF + LR

训练 1805/14000 条；移除弃权 12195 条。

word (1, 2) gram；验证集 sexist F1 选 C=0.1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 75.70% | 43.08% | 86.17% | 0.00% |
| test | 4000 | 75.75% | 43.10% | 86.20% | 0.00% |
