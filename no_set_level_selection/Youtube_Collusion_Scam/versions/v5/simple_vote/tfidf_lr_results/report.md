# v5 / simple_vote / TF-IDF + LR

训练 722/1256 条；移除弃权 534 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=0.1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 308 | 97.40% | 97.34% | 97.74% | 96.95% |
| test | 639 | 96.09% | 96.00% | 96.60% | 95.40% |
