# v5 / Snorkel / TF-IDF + LR

训练 829/1256 条；移除弃权 427 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 97.40% | 97.34% | 97.74% | 96.95% |
| test | 639 | 95.62% | 95.51% | 96.21% | 94.81% |
