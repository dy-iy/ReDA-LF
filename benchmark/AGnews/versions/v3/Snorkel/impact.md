# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14111 | 1740 |
| LF 覆盖 | 35474 → 42585 | 4147 → 5150 |
| LF 新增 / 丢失覆盖 | 7111 / 0 | 1003 / 0 |
| 聚合输出 | 35474 → 42585 | 4147 → 5150 |
| 新增 / 丢失输出 | 7111 / 0 | 1003 / 0 |
| 预测变化样本 | 7728 | 1063 |
| 类别翻转 | 617 | 60 |
| 投票未变但聚合预测变化 | 125 | 10 |
| LF 冲突 | 1505 → 1983 | 155 → 206 |
| 概率变化样本 | 42585 | 5150 |
| 最大概率差的均值 | 0.090202 | 0.091492 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.39% | 38.22% |
| 全量 Macro-F1 | 44.94% | 53.48% |

验证集：修复 968 · 退化 28 · 新增误标 93


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_team_play | 4611 | 671 |
| lf_technology_digital_media | 4137 | 454 |
| lf_business_deal_distress | 2214 | 280 |
| lf_business_retail_consumer | 937 | 194 |
| lf_business_energy_oil | 2417 | 163 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8c40557bf91aa9d5c1f093cdf8d27e691d0b1baad32d7672923f18cf44161ca3 | a6735aa1d9ba0579783d2ea17b8cd3adfe6cc54c2a105496ca14584d317b7f0e |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | 5ddc559e3d8d4a260f8c9ffe86e8dc54d46fec3b8be878db54a73b5d05c2674f |
| Snorkel/weak_labels.csv | a268fe303276e53a96550e754d82ad8a71e5686c50b6eca37d1c9ad6ccfe3204 | fbcc69c5dda11d1835000000083ad390b1511f05dc12e95ec52adaf5e656d501 |

</details>
