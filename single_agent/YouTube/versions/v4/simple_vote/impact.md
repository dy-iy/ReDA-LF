# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 538 | 25 |
| LF 覆盖 | 1286 → 1407 | 117 → 118 |
| LF 新增 / 丢失覆盖 | 121 / 0 | 1 / 0 |
| 聚合输出 | 1283 → 1405 | 117 → 118 |
| 新增 / 丢失输出 | 122 / 0 | 1 / 0 |
| 预测变化样本 | 122 | 1 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 9 | 0 → 0 |
| 概率变化样本 | 124 | 1 |
| 最大概率差的均值 | 0.035795 | 0.004167 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 97.50% | 98.33% |
| 全量 Macro-F1 | 98.70% | 99.09% |

验证集：修复 1 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sub4sub_selfpromo_spam | 252 | 18 |
| lf_metric_milestone_discussion_ham | 135 | 2 |
| lf_question_discussion_ham | 164 | 5 |
| lf_year_nostalgia_ham | 30 | 1 |
| lf_social_follow_spam | 21 | 0 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3f4a624531ebfcda966744838838df8bb6b1d00475a029c5a3e4054c4436e48a | c2042256e386f9f04ac2706ccffa6c11ddcd4c34431821714962e06263467125 |
| results/lf_votes.csv | 26300cb5c794879dfbba5d418892154332a4b141e74ae46e04421f2186faa452 | 49c2ff820f8240e0e0d1c159ac6fb2ae448ca52f2fede98c10d1507018720715 |
| simple_vote/weak_labels.csv | 0056d45a858b41f0689daa494cd6271edacfa84763e80427528c374dafefad72 | 20c8ccdebfd6c4a8e07ae5e52f0f4370bb23e228accfe8583e18f77e9a7305da |

</details>
