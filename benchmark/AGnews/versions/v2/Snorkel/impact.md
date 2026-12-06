# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 10152 | 1355 |
| LF 覆盖 | 30003 → 35474 | 3402 → 4147 |
| LF 新增 / 丢失覆盖 | 5863 / 392 | 828 / 83 |
| 聚合输出 | 30003 → 35474 | 3402 → 4147 |
| 新增 / 丢失输出 | 5863 / 392 | 828 / 83 |
| 预测变化样本 | 7370 | 1028 |
| 类别翻转 | 1115 | 117 |
| 投票未变但聚合预测变化 | 98 | 6 |
| LF 冲突 | 779 → 1505 | 82 → 155 |
| 概率变化样本 | 35866 | 4230 |
| 最大概率差的均值 | 0.048565 | 0.047105 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.32% | 30.39% |
| 全量 Macro-F1 | 36.94% | 44.94% |

验证集：修复 783 · 退化 54 · 新增误标 158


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
| Snorkel/metrics.json | dd8488c49d5c180f0c1fbd4eb99e9276e61211c16dcac8d356df3bd95f8074df | 8c40557bf91aa9d5c1f093cdf8d27e691d0b1baad32d7672923f18cf44161ca3 |
| results/lf_votes.csv | 15307b46c1ebfb009055a0d5a5f4b75192d131e04fa43704bafcb2995b991e61 | cefbffeaf19eb34144533cf145a1324a7dfd28d80a143731e05998dd50f6ae3e |
| Snorkel/weak_labels.csv | a78b18645fc4447aaaf26460a0d014189a016632215f4418b23421ff423ca49b | a268fe303276e53a96550e754d82ad8a71e5686c50b6eca37d1c9ad6ccfe3204 |

</details>
