# v5 / simple_vote / TF-IDF + LR

训练 13709/20000 条；移除弃权 6291 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 200 | 81.50% | 81.10% | 78.36% | 83.84% |
| test | 2500 | 80.52% | 79.98% | 76.69% | 83.27% |
