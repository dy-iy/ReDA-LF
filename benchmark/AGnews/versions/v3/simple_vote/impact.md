# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14111 | 1740 |
| LF 覆盖 | 35474 → 42585 | 4147 → 5150 |
| LF 新增 / 丢失覆盖 | 7111 / 0 | 1003 / 0 |
| 聚合输出 | 34261 → 41190 | 4013 → 4997 |
| 新增 / 丢失输出 | 7349 / 420 | 1026 / 42 |
| 预测变化样本 | 7769 | 1068 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1505 → 1983 | 155 → 206 |
| 概率变化样本 | 7947 | 1088 |
| 最大概率差的均值 | 0.058320 | 0.064947 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.78% | 37.53% |
| 全量 Macro-F1 | 44.33% | 52.94% |

验证集：修复 957 · 退化 26 · 新增误标 69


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
| simple_vote/metrics.json | 1fc544e9c39e2e474b7cce1da74c4f536aadb84575d64f740522b68e790aa181 | c1a11d90181837004a5d7b8b08226719fa70afa348770850ba313d6e3a3ff124 |
| results/lf_votes.csv | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e | 5ddc559e3d8d4a260f8c9ffe86e8dc54d46fec3b8be878db54a73b5d05c2674f |
| simple_vote/weak_labels.csv | 23dcc1ba05afe69e77996cdacaac945ae844964cba05e59b08950ab84643e6f8 | 8c1c2d93a79c4ecb04427d635d67fc1565d4a9000277f6627e03cc87cdf542d4 |

</details>
