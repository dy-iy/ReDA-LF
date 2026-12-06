# v8 / Snorkel / TF-IDF + LR

训练 3874/4571 条；ham 3378，spam 496；移除弃权 697 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 97.20% | 93.17% | 98.08% | 79.69% | 87.93% |
| test | 500 | 97.80% | 94.90% | 100.00% | 83.58% | 91.06% |
