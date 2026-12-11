# v5 / simple_vote / TF-IDF + LR

训练 875/1256 条；移除弃权 381 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 98.05% | 98.01% | 98.30% | 97.73% |
| test | 639 | 97.34% | 97.29% | 97.66% | 96.91% |
