# v5 / simple_vote / TF-IDF + LR

训练 17096/30400 条；移除弃权 13304 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 85.82% | 85.57% | 83.71% | 87.44% |
| test | 3800 | 87.39% | 87.09% | 85.09% | 89.08% |
