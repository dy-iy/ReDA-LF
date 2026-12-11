# v5 / simple_vote / TF-IDF + LR

训练 2744/4571 条；ham 2309，spam 435；移除弃权 1827 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 97.60% | 94.23% | 98.15% | 82.81% | 89.83% |
| test | 500 | 98.20% | 95.89% | 100.00% | 86.57% | 92.80% |
