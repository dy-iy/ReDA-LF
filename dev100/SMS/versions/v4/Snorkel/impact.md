# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 100 |
| 投票变化样本 | 546 | 13 |
| LF 覆盖 | 2544 → 2655 | 63 → 67 |
| LF 新增 / 丢失覆盖 | 111 / 0 | 4 / 0 |
| 聚合输出 | 2544 → 2655 | 63 → 67 |
| 新增 / 丢失输出 | 111 / 0 | 4 / 0 |
| 预测变化样本 | 126 | 4 |
| 类别翻转 | 15 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 16 | 0 → 0 |
| 概率变化样本 | 821 | 27 |
| 最大概率差的均值 | 0.007100 | 0.008130 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.00% | 67.00% |
| 全量 Macro-F1 | 84.96% | 86.73% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_casual_greeting | 107 | 5 |
| lf_ham_typo_relational | 228 | 7 |
| lf_ham_personal_future_plan | 238 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4176fec5815d1e8e28bd4e403792c34bd3f78c4985fc0cfd70f646f5b52f2339 | 56a54417e53fef4a803beb7ce00246aafcc112e45e3fb6cca23189c8815357dd |
| results/lf_votes.csv | 09fd5a6a271c5765f619628a048a2dbb78f789e3b9506c0843003a5a1d4f09af | 0d1ab470d15dc2d278695d4a5da1188ecfc69aaedd313212c12ed67eed769f0d |
| Snorkel/weak_labels.csv | fc18ee931d8287659cc84ce0046b4196a3ba1dce78fa387bc80b795e73975692 | 09d5c63c8493e257b8e1225c1dd9b6b4cba6dbc5f3fffbabc7f3672938a53c2b |

</details>
