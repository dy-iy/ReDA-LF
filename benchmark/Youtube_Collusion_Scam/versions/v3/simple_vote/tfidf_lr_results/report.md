# v3 / simple_vote / TF-IDF + LR

训练 612/1256 条；移除弃权 644 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 97.73% | 97.68% | 98.02% | 97.34% |
| test | 639 | 97.65% | 97.61% | 97.93% | 97.29% |
