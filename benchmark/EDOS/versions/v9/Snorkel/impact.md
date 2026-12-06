# v8 → v9 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 641 | 91 |
| LF 覆盖 | 5689 → 6073 | 822 → 880 |
| LF 新增 / 丢失覆盖 | 397 / 13 | 63 / 5 |
| 聚合输出 | 5689 → 6073 | 822 → 880 |
| 新增 / 丢失输出 | 397 / 13 | 63 / 5 |
| 预测变化样本 | 1812 | 252 |
| 类别翻转 | 1402 | 184 |
| 投票未变但聚合预测变化 | 1269 | 171 |
| LF 冲突 | 59 → 58 | 6 → 8 |
| 概率变化样本 | 3369 | 486 |
| 最大概率差的均值 | 0.013927 | 0.013970 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 28.70% | 34.10% |
| 全量 Macro-F1 | 36.85% | 43.47% |

验证集：修复 153 · 退化 45 · 新增误标 94


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_no_female_reference | 30 | 7 |
| lf_sexist_quantified_female_negative | 28 | 3 |
| lf_not_sexist_casual_gender_chat | 584 | 81 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | b5e4427b9dfa989f52f82f658470dd10d02a09ec39f8aee4846255c2c819ed98 | 7efd6d1f5bbf94ffcd4fc16e7d571f50979ea0dbc20c35e290314ff40e035715 |
| results/lf_votes.csv | ddb4eb128a8bb66d0d952cfdfda5d088399f72e02da0c58eb0ae8468f62920aa | f916dd614245280edfb1ee8f22163684197a3e47e99cbe0ce63c353ce38f5468 |
| Snorkel/weak_labels.csv | f63242c177486621ddb9a38df7d55339f19d3ad39b2492a58c06d810f127e16a | 17ee3c7af1c8602e015edc24be20925eb18e885b5041d410464825fef3346757 |

</details>
