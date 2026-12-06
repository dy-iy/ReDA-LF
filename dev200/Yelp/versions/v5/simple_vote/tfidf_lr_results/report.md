# v5 / simple_vote / TF-IDF + LR

训练 20778/30400 条；移除弃权 9622 条。

word (1, 2) gram；验证集 Positive F1 选 C=1；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 200 | 88.00% | 87.94% | 87.10% | 88.79% |
| test | 3800 | 90.58% | 90.47% | 89.45% | 91.49% |
