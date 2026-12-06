# v5 / simple_vote / TF-IDF + LR

训练 4266/4571 条；ham 3747，spam 519；移除弃权 305 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 97.80% | 94.83% | 96.49% | 85.94% | 90.91% |
| test | 500 | 99.00% | 97.77% | 100.00% | 92.54% | 96.12% |
