# v5 / simple_vote / TF-IDF + LR

训练 3334/4571 条；ham 2829，spam 505；移除弃权 1237 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 97.60% | 94.32% | 96.43% | 84.38% | 90.00% |
| test | 500 | 98.40% | 96.37% | 100.00% | 88.06% | 93.65% |
