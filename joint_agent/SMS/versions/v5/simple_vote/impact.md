# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1533 | 175 |
| LF 覆盖 | 2161 → 2777 | 230 → 302 |
| LF 新增 / 丢失覆盖 | 643 / 27 | 73 / 1 |
| 聚合输出 | 2129 → 2744 | 229 → 298 |
| 新增 / 丢失输出 | 662 / 47 | 73 / 4 |
| 预测变化样本 | 719 | 78 |
| 类别翻转 | 10 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 50 → 53 | 5 → 5 |
| 概率变化样本 | 724 | 79 |
| 最大概率差的均值 | 0.078192 | 0.077000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.60% | 59.60% |
| 全量 Macro-F1 | 73.20% | 82.01% |

验证集：修复 74 · 退化 4 · 新增误标 0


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
| simple_vote/metrics.json | 60a27e410e69fa399d0c603eaf6656be31607f2ca6f0c0b266797c66a5772ad6 | b2659626459757749c9cee71f1f2849a018cf6c522ca34d76a872087811bf4bd |
| results/lf_votes.csv | ddf6c450d3eac7b1973d185bb85e0c2a4d511bafb7e49ddc2fedbd4e390ef76d | b91d263fac811c16a20d4e31a10ecccc8b0851b44d5a9892f52d66def6a7ba8c |
| simple_vote/weak_labels.csv | c7a1756abe39b29f59ad34db628c1c7df81570deaaac348149aaa7ffd304a9b1 | 6a76f06334690e349adfb246caa696379ac947b1a72d7cc7c9ac35c76c5c87ac |

</details>
