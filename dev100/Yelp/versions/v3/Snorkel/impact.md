# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 100 |
| 投票变化样本 | 13668 | 53 |
| LF 覆盖 | 19930 → 20162 | 65 → 70 |
| LF 新增 / 丢失覆盖 | 1111 / 879 | 9 / 4 |
| 聚合输出 | 19930 → 20162 | 65 → 70 |
| 新增 / 丢失输出 | 1111 / 879 | 9 / 4 |
| 预测变化样本 | 3011 | 15 |
| 类别翻转 | 1021 | 2 |
| 投票未变但聚合预测变化 | 164 | 0 |
| LF 冲突 | 1699 → 2312 | 4 → 4 |
| 概率变化样本 | 19729 | 67 |
| 最大概率差的均值 | 0.083220 | 0.095938 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 52.00% | 60.00% |
| 全量 Macro-F1 | 59.48% | 68.59% |

验证集：修复 10 · 退化 2 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_net_balance | 2430 | 13 |
| lf_neg_nonreturn_warning | 2662 | 11 |
| lf_neg_wait_cost_complaint | 2581 | 7 |
| lf_pos_endorse_balance | 8728 | 35 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 563ddbfbb7d815a229d4e5fcaecfcd0f03bcf4aa120c865e66dfd5a9a7568e2d | a3b79e640ca68f5a6675b7e75e8bf0104359d7c8efd4065403a499f56a5619c7 |
| results/lf_votes.csv | b2fd63d8d4043e2c1862e901b9327d4943d32c43516e2fb532c76a8603e9f3ae | 8c2d1a44e33bca2e816c2383402fc32202424faea02b4b5b52e285b83af7ba1c |
| Snorkel/weak_labels.csv | 3063f543eab9fb85b86daef9b39c787cb66fa2f40e5a3c48d402817fb5631a5c | a34f30a147b1c01a0893e441c205565f283a0f18620c3f35046c636d5c6014e2 |

</details>
