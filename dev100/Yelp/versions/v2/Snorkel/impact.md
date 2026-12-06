# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 100 |
| 投票变化样本 | 18873 | 63 |
| LF 覆盖 | 5373 → 19930 | 20 → 65 |
| LF 新增 / 丢失覆盖 | 14557 / 0 | 45 / 0 |
| 聚合输出 | 5373 → 19930 | 20 → 65 |
| 新增 / 丢失输出 | 14557 / 0 | 45 / 0 |
| 预测变化样本 | 14697 | 45 |
| 类别翻转 | 140 | 0 |
| 投票未变但聚合预测变化 | 12 | 0 |
| LF 冲突 | 110 → 1699 | 0 → 4 |
| 概率变化样本 | 19930 | 65 |
| 最大概率差的均值 | 0.226756 | 0.221632 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.00% | 52.00% |
| 全量 Macro-F1 | 29.94% | 59.48% |

验证集：修复 33 · 退化 0 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_enthusiasm | 3747 | 15 |
| lf_neg_net_balance | 2718 | 9 |
| lf_neg_verdict_pattern | 3091 | 6 |
| lf_neg_negated_praise | 1110 | 5 |
| lf_pos_net_balance | 14905 | 52 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f57119389ac93f18c0d61aaaa0f34bb6235e3b7f54345019cb01cdb4da9362e1 | 563ddbfbb7d815a229d4e5fcaecfcd0f03bcf4aa120c865e66dfd5a9a7568e2d |
| results/lf_votes.csv | 1631ba1f4db0862a5b048efd3dbe67d7f228c9746453e105cffc51b1c3dcd121 | b2fd63d8d4043e2c1862e901b9327d4943d32c43516e2fb532c76a8603e9f3ae |
| Snorkel/weak_labels.csv | 1593f5b8b8668ceb5164cad014d88d5be3f3e8d6767587c15f0d4e17b58685d3 | 3063f543eab9fb85b86daef9b39c787cb66fa2f40e5a3c48d402817fb5631a5c |

</details>
