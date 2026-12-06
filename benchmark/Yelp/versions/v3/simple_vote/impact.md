# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4830 | 682 |
| LF 覆盖 | 13941 → 14945 | 1783 → 1908 |
| LF 新增 / 丢失覆盖 | 1004 / 0 | 125 / 0 |
| 聚合输出 | 13587 → 14541 | 1740 → 1861 |
| 新增 / 丢失输出 | 1084 / 130 | 134 / 13 |
| 预测变化样本 | 1221 | 147 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 574 → 748 | 70 → 96 |
| 概率变化样本 | 1336 | 167 |
| 最大概率差的均值 | 0.019688 | 0.019417 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.03% | 43.97% |
| 全量 Macro-F1 | 55.10% | 57.96% |

验证集：修复 119 · 退化 7 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_lukewarm_lexicon | 922 | 125 |
| lf_pos_superlative_short | 1176 | 160 |
| lf_pos_enthusiasm_lexicon | 2383 | 360 |
| lf_neg_service_friction_narrative | 395 | 51 |
| lf_neg_conclusion_lexicon | 407 | 53 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9457bb49b8e35eb1fbda030d2f11c406539a8f3331fb61d665ae0009b9876f3d | 9a5db68a2e0efafb4f3b7cdb8fb17666308994c1bf15d0e2774c27a6e9cff9d9 |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | e512517bd2a0a150186b041322f3558ec2c15c84e6eed8f920f77ae3380aed6e |
| simple_vote/weak_labels.csv | 6fb5166b7010a8ff97ece2e9a81efe79347e32875bac16be66326e6ca29aa7a8 | de6ce325bc9d3b7dd7242d85ac9b4d045008fb7347cb6412815e08f01d355b82 |

</details>
