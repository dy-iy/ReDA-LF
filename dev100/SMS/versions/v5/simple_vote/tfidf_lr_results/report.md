# v5 / simple_vote / TF-IDF + LR

训练 2920/4571 条；ham 2546，spam 374；移除弃权 1651 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 100 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| test | 500 | 96.80% | 92.31% | 100.00% | 76.12% | 86.44% |
