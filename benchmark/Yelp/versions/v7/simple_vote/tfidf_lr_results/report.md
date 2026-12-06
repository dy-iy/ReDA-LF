# v7 / simple_vote / TF-IDF + LR

训练 20738/30400 条；移除弃权 9662 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 3800 | 89.21% | 89.15% | 88.33% | 89.97% |
| test | 3800 | 91.18% | 91.09% | 90.18% | 92.00% |
