# v5 / simple_vote / TF-IDF + LR

训练 3456/4571 条；ham 3079，spam 377；移除弃权 1115 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 50 | 100.00% | 100.00% | 100.00% | 100.00% | 100.00% |
| test | 500 | 96.20% | 90.67% | 100.00% | 71.64% | 83.48% |
