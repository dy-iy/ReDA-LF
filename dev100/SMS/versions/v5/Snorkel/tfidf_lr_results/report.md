# v5 / Snorkel / TF-IDF + LR

训练 2935/4571 条；ham 2561，spam 374；移除弃权 1636 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 100 | 99.00% | 97.71% | 100.00% | 92.31% | 96.00% |
| test | 500 | 96.40% | 91.22% | 100.00% | 73.13% | 84.48% |
