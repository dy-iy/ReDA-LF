# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 100 |
| 投票变化样本 | 937 | 22 |
| LF 覆盖 | 2212 → 2544 | 53 → 63 |
| LF 新增 / 丢失覆盖 | 332 / 0 | 10 / 0 |
| 聚合输出 | 2212 → 2544 | 53 → 63 |
| 新增 / 丢失输出 | 332 / 0 | 10 / 0 |
| 预测变化样本 | 332 | 10 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 1 | 0 → 0 |
| 概率变化样本 | 1206 | 31 |
| 最大概率差的均值 | 0.019683 | 0.028966 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 53.00% | 63.00% |
| 全量 Macro-F1 | 76.56% | 84.96% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_cost_action | 143 | 4 |
| lf_ham_apology_soft | 101 | 2 |
| lf_ham_typo_chat | 298 | 8 |
| lf_ham_plan_question | 479 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f3e492a733dcf645e5be961106277aedd9d79efaf099994d36ff1e1d4fe3dd7e | 4176fec5815d1e8e28bd4e403792c34bd3f78c4985fc0cfd70f646f5b52f2339 |
| results/lf_votes.csv | 4162e66d3f528da7627bff902665f9c91a3c8a6deda28b1d92c9f9f4d3a86bce | 09fd5a6a271c5765f619628a048a2dbb78f789e3b9506c0843003a5a1d4f09af |
| Snorkel/weak_labels.csv | 78c6923f9a7f4a7d727d2ce15e1198eb626b014ab73a2940bfd2b8d5408fdf6d | fc18ee931d8287659cc84ce0046b4196a3ba1dce78fa387bc80b795e73975692 |

</details>
