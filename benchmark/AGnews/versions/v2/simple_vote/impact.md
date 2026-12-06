# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 10152 | 1355 |
| LF 覆盖 | 30003 → 35474 | 3402 → 4147 |
| LF 新增 / 丢失覆盖 | 5863 / 392 | 828 / 83 |
| 聚合输出 | 29241 → 34261 | 3324 → 4013 |
| 新增 / 丢失输出 | 6188 / 1168 | 860 / 171 |
| 预测变化样本 | 7408 | 1033 |
| 类别翻转 | 52 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 779 → 1505 | 82 → 155 |
| 概率变化样本 | 7448 | 1039 |
| 最大概率差的均值 | 0.054342 | 0.061729 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.07% | 29.78% |
| 全量 Macro-F1 | 36.70% | 44.33% |

验证集：修复 734 · 退化 49 · 新增误标 128


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 525 | 106 |
| lf_business_fx_commodities | 2889 | 369 |
| lf_world_mideast_nuclear | 2398 | 360 |
| lf_sports_cricket_terms | 451 | 135 |
| lf_business_corporate_action | 4282 | 410 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 751e3cc55dd51d3f23c4dec53bac8f1bdf05f6ae21f3ec17c2fff665905e5606 | 1fc544e9c39e2e474b7cce1da74c4f536aadb84575d64f740522b68e790aa181 |
| results/lf_votes.csv | 15307b46c1ebfb009055a0d5a5f4b75192d131e04fa43704bafcb2995b991e61 | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e |
| simple_vote/weak_labels.csv | 4e83f4e38a225f341dd0dcaf594bdb000da387691e054fe83349b420723642b6 | 23dcc1ba05afe69e77996cdacaac945ae844964cba05e59b08950ab84643e6f8 |

</details>
