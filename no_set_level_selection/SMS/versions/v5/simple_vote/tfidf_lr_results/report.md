# v5 / simple_vote / TF-IDF + LR

训练 3608/4571 条；ham 3063，spam 545；移除弃权 963 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 98.00% | 95.33% | 96.55% | 87.50% | 91.80% |
| test | 500 | 99.00% | 97.80% | 98.44% | 94.03% | 96.18% |
