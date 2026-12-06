# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 200 |
| 投票变化样本 | 2089 | 30 |
| LF 覆盖 | 8891 → 9037 | 97 → 103 |
| LF 新增 / 丢失覆盖 | 354 / 208 | 6 / 0 |
| 聚合输出 | 8891 → 9037 | 97 → 103 |
| 新增 / 丢失输出 | 354 / 208 | 6 / 0 |
| 预测变化样本 | 700 | 8 |
| 类别翻转 | 138 | 2 |
| 投票未变但聚合预测变化 | 5 | 0 |
| LF 冲突 | 210 → 212 | 4 → 3 |
| 概率变化样本 | 6754 | 81 |
| 最大概率差的均值 | 0.026356 | 0.033582 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.50% | 45.50% |
| 全量 Macro-F1 | 55.65% | 59.76% |

验证集：修复 8 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_enjoyment | 30 | 2 |
| lf_pos_netpolarity_tail | 269 | 2 |
| lf_contrast_last_clause | 287 | 8 |
| lf_pos_charm_delight | 698 | 10 |
| lf_neg_avoid_imperative | 918 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8d6bd7b480c74b2775b77d361c359ce2d14d3322f1136defa5357e819d6e4ca0 | 58e6b332875b2d4e418039c8e64ba55d245ae34987c46667ab41504aaa808b7d |
| results/lf_votes.csv | 3cc1432e15135ef1880d546df3766d6ceb57297ec9dafb11942a8616c0ab76cc | 29ad6f5cd6188bf1303f46bbf6275916aa6573724f929eefd448d99c06367254 |
| Snorkel/weak_labels.csv | 20414df5e2f3a68640ac8efc03524f10e2f8a82b4226387f09810e4599adf9fe | dd8e0c0687121e8bbbce1a4fd1568c43cca4412b1320c1882a14da69f7353c9e |

</details>
