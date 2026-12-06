# v7 → v8 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1400 | 150 |
| LF 覆盖 | 3747 → 3874 | 421 → 440 |
| LF 新增 / 丢失覆盖 | 127 / 0 | 19 / 0 |
| 聚合输出 | 3747 → 3874 | 421 → 440 |
| 新增 / 丢失输出 | 127 / 0 | 19 / 0 |
| 预测变化样本 | 145 | 19 |
| 类别翻转 | 18 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 26 → 44 | 3 → 3 |
| 概率变化样本 | 1274 | 144 |
| 最大概率差的均值 | 0.007469 | 0.006024 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 83.40% | 87.20% |
| 全量 Macro-F1 | 92.85% | 94.13% |

验证集：修复 19 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_wat_typo_question_ham | 905 | 97 |
| lf_dont_casual_clause_ham | 247 | 16 |
| lf_greeting_wellwish_ham | 110 | 10 |
| lf_personal_fact_phone_ham | 389 | 46 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5ea07112f47976232df482fd8c1da0b1edb2df4428d43bf3a4d9a85572d1fb48 | 3761b47ad23e1d8fd89d9f8a0e3483838d07d950dcb13673640422d4f2c8ab76 |
| results/lf_votes.csv | 33e89bd064fb460728770b1f2eedb1c961b4ef5c98a7e4b9be1be0b781bde2d0 | bff956a3b0c8a4933026c1a0f7ca24b8bc697dca15a751e4871b166a77805e97 |
| Snorkel/weak_labels.csv | 7d34ac37f9c6fb83046d6203b3b35e1da989ecb8f116752df97c515cc237e993 | ff76ff61248b88983874896a532117905713a78c08f83e5bdcf82f420c82365b |

</details>
