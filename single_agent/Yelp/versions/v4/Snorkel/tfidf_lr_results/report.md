# v4 / Snorkel / TF-IDF + LR

训练 25859/30400 条；移除弃权 4541 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 90.26% | 90.25% | 89.96% | 90.55% |
| test | 3800 | 91.97% | 91.94% | 91.40% | 92.47% |
