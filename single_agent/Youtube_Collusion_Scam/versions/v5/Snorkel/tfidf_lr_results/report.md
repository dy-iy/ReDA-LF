# v5 / Snorkel / TF-IDF + LR

训练 1031/1256 条；移除弃权 225 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 98.05% | 98.01% | 98.30% | 97.73% |
| test | 639 | 97.03% | 96.97% | 97.39% | 96.54% |
