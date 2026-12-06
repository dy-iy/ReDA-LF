# v5 / simple_vote / TF-IDF + LR

训练 741/1256 条；移除弃权 515 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=0.1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 50 | 100.00% | 100.00% | 100.00% | 100.00% |
| test | 639 | 98.59% | 98.57% | 98.74% | 98.40% |
