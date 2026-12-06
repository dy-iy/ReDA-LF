# v5 / simple_vote / TF-IDF + LR

训练 694/1256 条；移除弃权 562 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 100 | 99.00% | 98.98% | 99.12% | 98.85% |
| test | 639 | 97.18% | 97.13% | 97.53% | 96.73% |
