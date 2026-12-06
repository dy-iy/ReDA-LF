# v5 / Snorkel / TF-IDF + LR

训练 7665/20000 条；移除弃权 12335 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 83.84% | 83.69% | 82.14% | 85.24% |
| test | 2500 | 82.44% | 82.20% | 80.11% | 84.28% |
