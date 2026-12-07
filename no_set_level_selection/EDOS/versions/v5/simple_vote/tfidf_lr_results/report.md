# v5 / simple_vote / TF-IDF + LR

训练 4112/14000 条；移除弃权 9888 条。

word (1, 2) gram；验证集 sexist F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | not sexist F1 | sexist F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 2000 | 78.10% | 68.30% | 85.93% | 50.68% |
| test | 4000 | 76.78% | 67.08% | 84.95% | 49.21% |
