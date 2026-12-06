# v4 / simple_vote / TF-IDF + LR

训练 776/1256 条；移除弃权 480 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 95.78% | 95.66% | 96.38% | 94.94% |
| test | 639 | 93.90% | 93.71% | 94.79% | 92.63% |
