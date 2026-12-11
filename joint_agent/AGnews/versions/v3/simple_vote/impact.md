# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 14825 | 1591 |
| LF 覆盖 | 51567 → 55394 | 6145 → 6568 |
| LF 新增 / 丢失覆盖 | 4544 / 717 | 536 / 113 |
| 聚合输出 | 48992 → 52639 | 5847 → 6289 |
| 新增 / 丢失输出 | 5372 / 1725 | 630 / 188 |
| 预测变化样本 | 7140 | 824 |
| 类别翻转 | 43 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3460 → 4244 | 372 → 433 |
| 概率变化样本 | 7709 | 876 |
| 最大概率差的均值 | 0.049834 | 0.046721 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.94% | 46.32% |
| 全量 Macro-F1 | 57.21% | 60.56% |

验证集：修复 524 · 退化 119 · 新增误标 112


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
| simple_vote/metrics.json | 8d545463c5c55d815287e6fda1d44842302e9b78dfe516838c1385f7388d2494 | 4294b3076f83df920c4167df553508d58376926d56dd7e715609e10a3960d0ea |
| results/lf_votes.csv | 1efab210618b0d03f7981874ba2ca01bdfa3308f42afb34388b165f9b2862df9 | 9f69b87ab50bc27433c7bceb5e84689bd2d57c09c17f734fa76d082611cbaf16 |
| simple_vote/weak_labels.csv | a569952eafbeeb78c06457c10992082455e4282b964626312f3cbc001642e196 | 87ea8948ff6bdabc4821dbe296e761569a9becf65e61af6b9746bada50bee045 |

</details>
