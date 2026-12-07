# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 17726 | 1924 |
| LF 覆盖 | 51189 → 54045 | 6031 → 6404 |
| LF 新增 / 丢失覆盖 | 3384 / 528 | 435 / 62 |
| 聚合输出 | 49542 → 52617 | 5808 → 6208 |
| 新增 / 丢失输出 | 4031 / 956 | 522 / 122 |
| 预测变化样本 | 5041 | 651 |
| 类别翻转 | 54 | 7 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2549 → 2693 | 311 → 304 |
| 概率变化样本 | 5787 | 709 |
| 最大概率差的均值 | 0.036817 | 0.037442 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.68% | 45.72% |
| 全量 Macro-F1 | 57.38% | 60.13% |

验证集：修复 427 · 退化 63 · 新增误标 102


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_finance_energy | 2098 | 256 |
| lf_sports_game_report | 3808 | 499 |
| lf_science_research_signal | 2341 | 235 |
| lf_business_market_terms | 6677 | 556 |
| lf_tech_internet_security | 3757 | 453 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 358b77822c276cc2b8bbdab10320d040bcc6f5df107d3c2b95b81088897d2751 | e46c9f1f42d67b341c3e51de826f3b2d5a780259c4d8b07010f0bc7f923b29e3 |
| results/lf_votes.csv | 0b2ac53f3120699b76a6c6c8bc8320ea346dab0274219241f021809bf88f49cd | 59364d64d4b073700c5e7973654b423e24c1767a282afa949894018161c63f61 |
| simple_vote/weak_labels.csv | 1f22bbc11a1696c2810bd2cbbc658e6d5ee4b583f8aed76506c03b5544a2e020 | 50e0b6a15a67b0ade255eb2bb945f3235d19729feb93e453757d6b32204f185c |

</details>
