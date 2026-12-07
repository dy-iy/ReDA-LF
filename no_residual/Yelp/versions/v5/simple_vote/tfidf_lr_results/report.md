# v5 / simple_vote / TF-IDF + LR

训练 18940/30400 条；移除弃权 11460 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 87.39% | 87.27% | 86.00% | 88.54% |
| test | 3800 | 89.11% | 88.95% | 87.63% | 90.26% |
