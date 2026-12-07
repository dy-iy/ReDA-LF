# v5 / simple_vote / TF-IDF + LR

训练 1009/1256 条；移除弃权 247 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 96.75% | 96.67% | 97.19% | 96.15% |
| test | 639 | 94.52% | 94.37% | 95.30% | 93.43% |
