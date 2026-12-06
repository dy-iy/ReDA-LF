# v5 / simple_vote / TF-IDF + LR

训练 20528/30400 条；移除弃权 9872 条。

word (1, 2) gram；验证集 Positive F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | Negative F1 | Positive F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 100 | 83.00% | 82.86% | 81.32% | 84.40% |
| test | 3800 | 88.42% | 88.21% | 86.65% | 89.78% |
