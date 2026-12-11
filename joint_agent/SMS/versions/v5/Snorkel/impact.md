# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1533 | 175 |
| LF 覆盖 | 2161 → 2777 | 230 → 302 |
| LF 新增 / 丢失覆盖 | 643 / 27 | 73 / 1 |
| 聚合输出 | 2161 → 2777 | 230 → 302 |
| 新增 / 丢失输出 | 643 / 27 | 73 / 1 |
| 预测变化样本 | 744 | 84 |
| 类别翻转 | 74 | 10 |
| 投票未变但聚合预测变化 | 14 | 1 |
| LF 冲突 | 50 → 53 | 5 → 5 |
| 概率变化样本 | 2408 | 265 |
| 最大概率差的均值 | 0.043073 | 0.044633 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.00% | 58.40% |
| 全量 Macro-F1 | 71.10% | 78.63% |

验证集：修复 75 · 退化 8 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_subscription_charge | 352 | 43 |
| lf_ham_casual_reaction | 655 | 68 |
| lf_ham_first_person_narrative | 489 | 52 |
| lf_ham_personal_msg_request | 200 | 20 |
| lf_ham_schedule_casual | 172 | 23 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 62e212aec1442a641ac366c8cb997f5d59880f5e3b336e60a73cdae552151ff1 | 63dfa65d6ed26d11dc9e62ceed9b303b57e541e71c128acfb6801d70154c7b42 |
| results/lf_votes.csv | ddf6c450d3eac7b1973d185bb85e0c2a4d511bafb7e49ddc2fedbd4e390ef76d | b91d263fac811c16a20d4e31a10ecccc8b0851b44d5a9892f52d66def6a7ba8c |
| Snorkel/weak_labels.csv | d6bac7f85251aa30e2b3aa4d7210d6446526ab38f7be58aae254310e752600f9 | cbcd921d6b9aae7aa16d210419fa800c5789b5e79f59ed80fdb1536eb75afa33 |

</details>
