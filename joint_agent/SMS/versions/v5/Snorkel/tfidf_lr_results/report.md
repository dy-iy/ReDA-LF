# v5 / Snorkel / TF-IDF + LR

训练 2777/4571 条；ham 2391，spam 386；移除弃权 1794 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 95.60% | 88.39% | 100.00% | 65.62% | 79.25% |
| test | 500 | 95.00% | 87.13% | 100.00% | 62.69% | 77.06% |
