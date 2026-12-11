# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 36623 | 4439 |
| LF 覆盖 | 30003 → 51567 | 3402 → 6145 |
| LF 新增 / 丢失覆盖 | 23756 / 2192 | 3039 / 296 |
| 聚合输出 | 30003 → 51567 | 3402 → 6145 |
| 新增 / 丢失输出 | 23756 / 2192 | 3039 / 296 |
| 预测变化样本 | 26685 | 3436 |
| 类别翻转 | 737 | 101 |
| 投票未变但聚合预测变化 | 83 | 3 |
| LF 冲突 | 779 → 3460 | 82 → 372 |
| 概率变化样本 | 53759 | 6441 |
| 最大概率差的均值 | 0.189120 | 0.181854 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.32% | 44.48% |
| 全量 Macro-F1 | 36.94% | 58.33% |

验证集：修复 2605 · 退化 185 · 新增误标 523


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 13241 | 1518 |
| lf_sports_match_report | 7127 | 1086 |
| lf_business_company_deal | 6394 | 688 |
| lf_business_currency_commodities | 3552 | 410 |
| lf_technology_product_gadgets | 8551 | 986 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | dd8488c49d5c180f0c1fbd4eb99e9276e61211c16dcac8d356df3bd95f8074df | e29dee19e8533d4f25ff3cdedb71d061a18f33e1e14cd55994be6f36ec203122 |
| results/lf_votes.csv | 15307b46c1ebfb009055a0d5a5f4b75192d131e04fa43704bafcb2995b991e61 | 1efab210618b0d03f7981874ba2ca01bdfa3308f42afb34388b165f9b2862df9 |
| Snorkel/weak_labels.csv | a78b18645fc4447aaaf26460a0d014189a016632215f4418b23421ff423ca49b | e710dede3391c111b51371a3ccfbd6b2e542abfe65876f139559415cc4d923b2 |

</details>
