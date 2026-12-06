# v2 / simple_vote / TF-IDF + LR

训练 1603/4571 条；ham 1107，spam 496；移除弃权 2968 条。

词 1–2 gram；验证集 spam F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 97.60% | 94.40% | 94.83% | 85.94% | 90.16% |
| test | 500 | 98.00% | 95.46% | 98.31% | 86.57% | 92.06% |
