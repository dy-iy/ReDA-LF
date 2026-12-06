# v5 / simple_vote / TF-IDF + LR

训练 585/1256 条；移除弃权 671 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 200 | 98.00% | 97.96% | 98.25% | 97.67% |
| test | 639 | 97.97% | 97.93% | 98.20% | 97.66% |
