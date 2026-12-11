# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14825 | 1591 |
| LF 覆盖 | 51567 → 55394 | 6145 → 6568 |
| LF 新增 / 丢失覆盖 | 4544 / 717 | 536 / 113 |
| 聚合输出 | 51567 → 55394 | 6145 → 6568 |
| 新增 / 丢失输出 | 4544 / 717 | 536 / 113 |
| 预测变化样本 | 7054 | 823 |
| 类别翻转 | 1793 | 174 |
| 投票未变但聚合预测变化 | 377 | 45 |
| LF 冲突 | 3460 → 4244 | 372 → 433 |
| 概率变化样本 | 56111 | 6681 |
| 最大概率差的均值 | 0.090011 | 0.085313 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.48% | 47.84% |
| 全量 Macro-F1 | 58.33% | 61.65% |

验证集：修复 553 · 退化 150 · 新增误标 151


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_company_deal | 4808 | 505 |
| lf_business_market_metrics | 6622 | 561 |
| lf_sports_roster_transaction | 2199 | 322 |
| lf_business_retail_consumer | 569 | 142 |
| lf_scitech_space_earth | 1585 | 172 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e29dee19e8533d4f25ff3cdedb71d061a18f33e1e14cd55994be6f36ec203122 | 090339656bb0d6d61ac392ad8ed3d89608ec828944856e6713e3ee4ba1c37755 |
| results/lf_votes.csv | 1efab210618b0d03f7981874ba2ca01bdfa3308f42afb34388b165f9b2862df9 | 9f69b87ab50bc27433c7bceb5e84689bd2d57c09c17f734fa76d082611cbaf16 |
| Snorkel/weak_labels.csv | e710dede3391c111b51371a3ccfbd6b2e542abfe65876f139559415cc4d923b2 | 3516dd0826cbe13cb9c7d11b586ccfc90347f18406bce16e78b8bd89d1ba6f9a |

</details>
