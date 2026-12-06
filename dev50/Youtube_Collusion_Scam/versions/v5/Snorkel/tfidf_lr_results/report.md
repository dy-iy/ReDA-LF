# v5 / Snorkel / TF-IDF + LR

训练 777/1256 条；移除弃权 479 条。

word (1, 2) gram；验证集 collusion scam F1 选 C=10；seed=42；完整预测、不弃权。

| 集合 | 条数 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| valid | 50 | 98.00% | 97.98% | 98.18% | 97.78% |
| test | 639 | 96.56% | 96.53% | 96.84% | 96.22% |
