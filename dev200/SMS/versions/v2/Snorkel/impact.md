# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 200 |
| 投票变化样本 | 2322 | 103 |
| LF 覆盖 | 266 → 2477 | 12 → 110 |
| LF 新增 / 丢失覆盖 | 2211 / 0 | 98 / 0 |
| 聚合输出 | 266 → 2477 | 12 → 110 |
| 新增 / 丢失输出 | 2211 / 0 | 98 / 0 |
| 预测变化样本 | 2381 | 104 |
| 类别翻转 | 170 | 6 |
| 投票未变但聚合预测变化 | 115 | 5 |
| LF 冲突 | 0 → 41 | 0 → 1 |
| 概率变化样本 | 2477 | 110 |
| 最大概率差的均值 | 0.091860 | 0.092536 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 3.00% | 54.50% |
| 全量 Macro-F1 | 3.23% | 76.18% |

验证集：修复 103 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_premium_rate | 272 | 15 |
| lf_ham_conversational_short | 2013 | 85 |
| lf_ham_placeholder_chat | 157 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | aec01515c9c9f869f77dba083ec754e50e1c06e0f954d13d2cd88bbac3cde4aa | 36944435a125c5cf5badac919a5474b50fc2cc279c2a730984409419b3c635bf |
| results/lf_votes.csv | 877372e15adf60d4c7c992d8ffa135f6486bce7264588e2edb84196a94195153 | 0baa3a20e0e8b77a7d3fd52f636f643174749a36a21ef7e3ef9d649e16023762 |
| Snorkel/weak_labels.csv | 60fe57d7d27211b1536a495a81c89758aae925be190d8b389773f1e8ecf8b359 | af56a3a0dd4be4ae557289905df97ece74876176216f560a0cbcd1fb0faeb908 |

</details>
