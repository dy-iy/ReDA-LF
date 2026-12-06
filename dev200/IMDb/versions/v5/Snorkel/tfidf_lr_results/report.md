# v5 / Snorkel / TF-IDF + LR

训练 14625/20000 条；移除弃权 5375 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 200 | 82.50% | 82.22% | 80.00% | 84.44% |
| test | 2500 | 81.36% | 80.97% | 78.24% | 83.69% |
