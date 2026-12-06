# v6 / simple_vote / TF-IDF + LR

训练 832/1256 条；移除弃权 424 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 97.08% | 97.01% | 97.46% | 96.55% |
| test | 639 | 96.71% | 96.64% | 97.13% | 96.16% |
