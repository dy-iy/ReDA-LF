# v5 / simple_vote / TF-IDF + LR

训练 13251/20000 条；移除弃权 6749 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 50 | 94.00% | 94.00% | 94.12% | 93.88% |
| test | 2500 | 85.40% | 85.40% | 85.36% | 85.44% |
