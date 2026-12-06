# v5 → v6 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 8480 | 1097 |
| LF 覆盖 | 19573 → 20704 | 2553 → 2675 |
| LF 新增 / 丢失覆盖 | 1153 / 22 | 124 / 2 |
| 聚合输出 | 19573 → 20704 | 2553 → 2675 |
| 新增 / 丢失输出 | 1153 / 22 | 124 / 2 |
| 预测变化样本 | 1572 | 163 |
| 类别翻转 | 397 | 37 |
| 投票未变但聚合预测变化 | 22 | 2 |
| LF 冲突 | 2296 → 2653 | 296 → 336 |
| 概率变化样本 | 13391 | 1684 |
| 最大概率差的均值 | 0.037779 | 0.033377 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.74% | 61.00% |
| 全量 Macro-F1 | 69.33% | 70.75% |

验证集：修复 114 · 退化 28 · 新增误标 47


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_dismissal_pattern | 88 | 12 |
| lf_neg_mixed_net_negative | 2627 | 292 |
| lf_neg_phone_billing_dispute | 267 | 36 |
| lf_pos_tail_net_praise | 5261 | 728 |
| lf_neg_final_verdict_lexicon | 871 | 99 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | af801e43124864cca6d6d4e4abe573aa44c94c1a8b879126ffd0e012d9b38157 | 648fc20e35d8058d35d59f08404aed0c4d201df699791ccd97ede09aff0e58ac |
| results/lf_votes.csv | e43401008bded48b1e13775d0eb7ab9c5ff7f384f4b2e5372e4301b770a8f8bf | 75c18e7275ca18f3a8defd6c8ebde52320fc8bb9e431a0bc347184af16f8d393 |
| Snorkel/weak_labels.csv | 6067ecaa937adf763d7d26dcd865b09c6aaaa5b1c8a4eec17ac0b9d95cfceea1 | 42f706387dcbb31d182cf832ed0437c473d76ada9f8054ee27ecb1e24eaab2c9 |

</details>
