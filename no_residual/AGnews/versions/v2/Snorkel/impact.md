# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 29683 | 3617 |
| LF 覆盖 | 30003 → 46059 | 3402 → 5411 |
| LF 新增 / 丢失覆盖 | 16609 / 553 | 2077 / 68 |
| 聚合输出 | 30003 → 46059 | 3402 → 5411 |
| 新增 / 丢失输出 | 16609 / 553 | 2077 / 68 |
| 预测变化样本 | 19176 | 2363 |
| 类别翻转 | 2014 | 218 |
| 投票未变但聚合预测变化 | 249 | 29 |
| LF 冲突 | 779 → 3182 | 82 → 379 |
| 概率变化样本 | 46612 | 5479 |
| 最大概率差的均值 | 0.219894 | 0.211266 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.32% | 37.71% |
| 全量 Macro-F1 | 36.94% | 51.44% |

验证集：修复 1771 · 退化 164 · 新增误标 497


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_technology_science | 1127 | 157 |
| lf_business_finance_energy | 13278 | 1484 |
| lf_world_diplomacy_institutions | 8641 | 1184 |
| lf_tech_consumer_electronics | 6078 | 768 |
| lf_business_deal_company_suffix | 5426 | 556 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | dd8488c49d5c180f0c1fbd4eb99e9276e61211c16dcac8d356df3bd95f8074df | 89b1b6f7f3c7cc1afe2638e3e4bd1933c738990ae5e7162933b32977d5733dc4 |
| results/lf_votes.csv | 15307b46c1ebfb009055a0d5a5f4b75192d131e04fa43704bafcb2995b991e61 | 1c1d307704152d1191ecb3e75f39d66af42e5bf1f41d5afd3ac2d1fabb778f18 |
| Snorkel/weak_labels.csv | a78b18645fc4447aaaf26460a0d014189a016632215f4418b23421ff423ca49b | d3f4c70323bbf24b33d993daf02e8e9fbc4567c5606b6ac86fe49c3a27532786 |

</details>
