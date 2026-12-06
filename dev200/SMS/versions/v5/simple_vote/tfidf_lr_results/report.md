# v5 / simple_vote / TF-IDF + LR

训练 2829/4571 条；ham 2416，spam 413；移除弃权 1742 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 200 | 98.00% | 95.43% | 95.83% | 88.46% | 92.00% |
| test | 500 | 97.20% | 93.56% | 96.49% | 82.09% | 88.71% |
