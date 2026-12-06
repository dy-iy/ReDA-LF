# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 200 |
| 投票变化样本 | 260 | 9 |
| LF 覆盖 | 2810 → 2877 | 136 → 141 |
| LF 新增 / 丢失覆盖 | 67 / 0 | 5 / 0 |
| 聚合输出 | 2765 → 2829 | 135 → 140 |
| 新增 / 丢失输出 | 67 / 3 | 5 / 0 |
| 预测变化样本 | 70 | 5 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 49 | 1 → 1 |
| 概率变化样本 | 70 | 5 |
| 最大概率差的均值 | 0.007657 | 0.012500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.50% | 70.00% |
| 全量 Macro-F1 | 86.10% | 88.00% |

验证集：修复 5 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_commercial_disclosure | 30 | 2 |
| lf_ham_personal_logistics_place | 96 | 3 |
| lf_ham_casual_imperative_advice | 61 | 2 |
| lf_ham_casual_greeting_tc | 81 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b34faa7f5c5f955f9d2b90d7e08736a55ffb53b561416b1cf4d2abccfbc249cd | 3a0456ddcd7a67067deeb0b12ec495ad7f745896b20290e8de4f955609b7e1dc |
| results/lf_votes.csv | c21b16a19685f4547f0ee018447722b4005d73804300a407cc0309792326e5f8 | 2b13eddfe63fc7df97dc30fc5d1f72cd409bedaa693dcf80ce9bdc134f60c20c |
| simple_vote/weak_labels.csv | f1064b11d20ea497c1b61390ecefdbd91363df7a94ff37ceb31dda255d5f39c6 | 7919a9e2d72917fc76e70977d334bb6dac402906aee2fe56b8d34c24bb923d0b |

</details>
