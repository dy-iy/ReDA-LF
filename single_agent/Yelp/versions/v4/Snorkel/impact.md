# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 23762 | 3047 |
| LF 覆盖 | 21446 → 25859 | 2745 → 3271 |
| LF 新增 / 丢失覆盖 | 4413 / 0 | 526 / 0 |
| 聚合输出 | 21446 → 25859 | 2745 → 3271 |
| 新增 / 丢失输出 | 4413 / 0 | 526 / 0 |
| 预测变化样本 | 5196 | 624 |
| 类别翻转 | 783 | 98 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 2152 → 4598 | 284 → 605 |
| 概率变化样本 | 20527 | 2619 |
| 最大概率差的均值 | 0.106294 | 0.104344 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.11% | 74.47% |
| 全量 Macro-F1 | 73.25% | 80.00% |

验证集：修复 471 · 退化 39 · 新增误标 153


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_food_experience | 12994 | 1701 |
| lf_negative_food_experience | 9126 | 1130 |
| lf_positive_value_and_recommendation | 3399 | 520 |
| lf_negative_service_and_value | 5096 | 630 |
| lf_positive_atmosphere_and_convenience | 8068 | 1053 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 668c6eecbd2236baa17ce18232608478efb9878ce92810a66a30b852486f5a7e | 04ecabdcb33312f7c3ff1dfb4a71889423933867fe3ead2b3a681b1c78e98e98 |
| results/lf_votes.csv | b595dbdf3539d34cd3a0c833fd1a4036e7b5d19abf2e7be81bc3b0c2b16f091b | 522de28e3a3bf14615aad726bb7d7deecc7a81d71a055d165643f8fd043e2815 |
| Snorkel/weak_labels.csv | 74c62796d1cf0b417556327e57e514a291690e5490395d8f7d6c07cee51d0b49 | e5c6cc0758eb322f79ff5c874eb4a786205083603804fbe0508405ebe1bf79f8 |

</details>
