# v7 → v8 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 478 | 73 |
| LF 覆盖 | 5795 → 5689 | 836 → 822 |
| LF 新增 / 丢失覆盖 | 135 / 241 | 20 / 34 |
| 聚合输出 | 5795 → 5689 | 836 → 822 |
| 新增 / 丢失输出 | 135 / 241 | 20 / 34 |
| 预测变化样本 | 1015 | 137 |
| 类别翻转 | 639 | 83 |
| 投票未变但聚合预测变化 | 602 | 76 |
| LF 冲突 | 83 → 59 | 13 → 6 |
| 概率变化样本 | 3272 | 465 |
| 最大概率差的均值 | 0.015118 | 0.016539 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.10% | 28.70% |
| 全量 Macro-F1 | 32.98% | 36.85% |

验证集：修复 82 · 退化 30 · 新增误标 21


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_no_female_reference | 369 | 56 |
| lf_sexist_gendered_identity_insult | 9 | 4 |
| lf_sexist_dehumanizing_female_animal | 41 | 3 |
| lf_sexist_women_inferiority_comparison | 17 | 3 |
| lf_not_sexist_gender_question_no_insult | 42 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0e6e35d44184da29d04e29103d79b5a452890d938fcd0d46fcdf788afb07acdb | b5e4427b9dfa989f52f82f658470dd10d02a09ec39f8aee4846255c2c819ed98 |
| results/lf_votes.csv | 4785e381ae0e018e54da2f3787153e68feb306a8e2af263f85f718b1319d8ea3 | ddb4eb128a8bb66d0d952cfdfda5d088399f72e02da0c58eb0ae8468f62920aa |
| Snorkel/weak_labels.csv | c45a1b613e57a219a49decb56552a8c03a2b6941fdd5b12126e4ea1cfdd89f53 | f63242c177486621ddb9a38df7d55339f19d3ad39b2492a58c06d810f127e16a |

</details>
