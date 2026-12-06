# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4830 | 682 |
| LF 覆盖 | 13941 → 14945 | 1783 → 1908 |
| LF 新增 / 丢失覆盖 | 1004 / 0 | 125 / 0 |
| 聚合输出 | 13941 → 14945 | 1783 → 1908 |
| 新增 / 丢失输出 | 1004 / 0 | 125 / 0 |
| 预测变化样本 | 1350 | 169 |
| 类别翻转 | 346 | 44 |
| 投票未变但聚合预测变化 | 256 | 32 |
| LF 冲突 | 574 → 748 | 70 → 96 |
| 概率变化样本 | 13327 | 1615 |
| 最大概率差的均值 | 0.050834 | 0.049696 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.50% | 43.97% |
| 全量 Macro-F1 | 55.40% | 57.33% |

验证集：修复 125 · 退化 31 · 新增误标 44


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
| Snorkel/metrics.json | 6e72348bef6afa2a4d71d2d87d9733d3e53f52da1dccf8c9f96b3208239c543e | aae0b4e62d08676b7c1045ae693cb14227686c465e88ec0904795bba7000d766 |
| results/lf_votes.csv | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 | e512517bd2a0a150186b041322f3558ec2c15c84e6eed8f920f77ae3380aed6e |
| Snorkel/weak_labels.csv | 16feff5140b03bb5a1398259e2bc00afe24abf777b6e7801a411a0e06715a589 | 45fef9ad01123e946fab3319ee108cd6328525ef391d6f0258a40c8999e8cc22 |

</details>
