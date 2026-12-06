# v5 / simple_vote / TF-IDF + LR

训练 7380/20000 条；移除弃权 12620 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2500 | 83.36% | 83.18% | 81.41% | 84.94% |
| test | 2500 | 82.04% | 81.72% | 79.28% | 84.15% |
