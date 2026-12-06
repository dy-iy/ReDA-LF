# v5 / Snorkel / TF-IDF + LR

训练 4272/4571 条；ham 3753，spam 519；移除弃权 299 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 97.80% | 94.75% | 98.18% | 84.38% | 90.76% |
| test | 500 | 98.80% | 97.31% | 100.00% | 91.04% | 95.31% |
