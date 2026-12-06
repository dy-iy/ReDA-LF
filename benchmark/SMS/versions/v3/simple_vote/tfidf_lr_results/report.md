# v3 / simple_vote / TF-IDF + LR

训练 2553/4571 条；ham 2061，spam 492；移除弃权 2018 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 97.20% | 93.47% | 93.10% | 84.38% | 88.52% |
| test | 500 | 98.40% | 96.37% | 100.00% | 88.06% | 93.65% |
