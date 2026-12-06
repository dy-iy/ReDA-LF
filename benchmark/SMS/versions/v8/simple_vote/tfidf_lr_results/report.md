# v8 / simple_vote / TF-IDF + LR

训练 3857/4571 条；ham 3355，spam 502；移除弃权 714 条。

词 1–2 gram；验证集 spam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Spam Precision | Spam Recall | Spam F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| valid | 500 | 98.00% | 95.27% | 98.21% | 85.94% | 91.67% |
| test | 500 | 98.40% | 96.37% | 100.00% | 88.06% | 93.65% |
