# v4 / Snorkel / TF-IDF + LR

训练 19221/30400 条；移除弃权 11179 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 82.16% | 81.60% | 78.38% | 84.81% |
| test | 3800 | 83.08% | 82.40% | 78.94% | 85.86% |
