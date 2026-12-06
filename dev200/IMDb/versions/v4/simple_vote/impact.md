# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 200 |
| 投票变化样本 | 5347 | 60 |
| LF 覆盖 | 9037 → 11535 | 103 → 126 |
| LF 新增 / 丢失覆盖 | 2500 / 2 | 23 / 0 |
| 聚合输出 | 8920 → 11061 | 101 → 119 |
| 新增 / 丢失输出 | 2566 / 425 | 24 / 6 |
| 预测变化样本 | 3023 | 30 |
| 类别翻转 | 32 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 212 → 831 | 3 → 12 |
| 概率变化样本 | 3253 | 34 |
| 最大概率差的均值 | 0.077910 | 0.080833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.50% | 53.50% |
| 全量 Macro-F1 | 60.16% | 66.98% |

验证集：修复 19 · 退化 3 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 67 | 2 |
| lf_neg_craft_defect_net | 5056 | 56 |
| lf_neg_narrative_flaws_tail | 759 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b40d527e9c7f5b9cf2c7f152911b1ae3f4b22f475844422bfbf0abb525b8a7fa | 17b43a5497f98ba58f81260871b27deaadd0a4c3b8aec0f4104df870de342886 |
| results/lf_votes.csv | 29ad6f5cd6188bf1303f46bbf6275916aa6573724f929eefd448d99c06367254 | d239d099d6f195f085936d56f2155a11c69033eecc4c4295b1725091b45b1439 |
| simple_vote/weak_labels.csv | 0c32763ceedfa7417f50cdfbd45058db8416bebd983b56febca83c24a72abd83 | 7667663e28eaa2ce247fe959c4c74d73fd99f523a926f829375b9fdc09babff8 |

</details>
