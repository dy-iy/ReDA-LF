# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 36623 | 4439 |
| LF 覆盖 | 30003 → 51567 | 3402 → 6145 |
| LF 新增 / 丢失覆盖 | 23756 / 2192 | 3039 / 296 |
| 聚合输出 | 29241 → 48992 | 3324 → 5847 |
| 新增 / 丢失输出 | 23334 / 3583 | 2991 / 468 |
| 预测变化样本 | 27143 | 3498 |
| 类别翻转 | 226 | 39 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 779 → 3460 | 82 → 372 |
| 概率变化样本 | 28657 | 3664 |
| 最大概率差的均值 | 0.211137 | 0.217819 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.07% | 42.94% |
| 全量 Macro-F1 | 36.70% | 57.21% |

验证集：修复 2550 · 退化 285 · 新增误标 477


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
| simple_vote/metrics.json | 751e3cc55dd51d3f23c4dec53bac8f1bdf05f6ae21f3ec17c2fff665905e5606 | 8d545463c5c55d815287e6fda1d44842302e9b78dfe516838c1385f7388d2494 |
| results/lf_votes.csv | 15307b46c1ebfb009055a0d5a5f4b75192d131e04fa43704bafcb2995b991e61 | 1efab210618b0d03f7981874ba2ca01bdfa3308f42afb34388b165f9b2862df9 |
| simple_vote/weak_labels.csv | 4e83f4e38a225f341dd0dcaf594bdb000da387691e054fe83349b420723642b6 | a569952eafbeeb78c06457c10992082455e4282b964626312f3cbc001642e196 |

</details>
