# v5 / Snorkel / TF-IDF + LR

训练 2877/4571 条；ham 2464，spam 413；移除弃权 1694 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 200 | 98.00% | 95.43% | 95.83% | 88.46% | 92.00% |
| test | 500 | 96.40% | 91.35% | 98.04% | 74.63% | 84.75% |
