# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 29683 | 3617 |
| LF 覆盖 | 30003 → 46059 | 3402 → 5411 |
| LF 新增 / 丢失覆盖 | 16609 / 553 | 2077 / 68 |
| 聚合输出 | 29241 → 44048 | 3324 → 5143 |
| 新增 / 丢失输出 | 16569 / 1762 | 2033 / 214 |
| 预测变化样本 | 18656 | 2294 |
| 类别翻转 | 325 | 47 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 779 → 3182 | 82 → 379 |
| 概率变化样本 | 19590 | 2419 |
| 最大概率差的均值 | 0.142821 | 0.141757 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.07% | 37.24% |
| 全量 Macro-F1 | 36.70% | 51.63% |

验证集：修复 1717 · 退化 136 · 新增误标 363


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
| simple_vote/metrics.json | 751e3cc55dd51d3f23c4dec53bac8f1bdf05f6ae21f3ec17c2fff665905e5606 | c8b176f3e64d0b0d0b3d16d140e32b2d5f3670fe6259f9930053f1be4bec036e |
| results/lf_votes.csv | 15307b46c1ebfb009055a0d5a5f4b75192d131e04fa43704bafcb2995b991e61 | 1c1d307704152d1191ecb3e75f39d66af42e5bf1f41d5afd3ac2d1fabb778f18 |
| simple_vote/weak_labels.csv | 4e83f4e38a225f341dd0dcaf594bdb000da387691e054fe83349b420723642b6 | 50afe9417046ff2a588980e8013a2355d5e1d36670c6b2af8ab5a12f9f32c9c8 |

</details>
