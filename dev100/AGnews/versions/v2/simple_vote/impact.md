# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 100 |
| 投票变化样本 | 45580 | 61 |
| LF 覆盖 | 30003 → 54427 | 34 → 67 |
| LF 新增 / 丢失覆盖 | 24770 / 346 | 34 / 1 |
| 聚合输出 | 29241 → 52575 | 34 → 62 |
| 新增 / 丢失输出 | 24729 / 1395 | 32 / 4 |
| 预测变化样本 | 26319 | 36 |
| 类别翻转 | 195 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 779 → 2745 | 0 → 6 |
| 概率变化样本 | 27445 | 39 |
| 最大概率差的均值 | 0.204331 | 0.270833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.00% | 55.00% |
| 全量 Macro-F1 | 39.56% | 65.78% |

验证集：修复 29 · 退化 1 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_technology_computing | 1722 | 2 |
| lf_sports_match_lexicon | 16626 | 28 |
| lf_business_finance_lexicon | 9105 | 10 |
| lf_tech_consumer_digital | 7445 | 11 |
| lf_world_security_diplomacy | 13481 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 046ed8ab87da59cea0fa5247c6c45aecdce6b8597549f818189dd557ab0018e1 | 663dfff9eab493034809e5892d6fc176ee699f1c00829b0fb36985d884d5b52e |
| results/lf_votes.csv | e2f5b8d3f8e21a03ec3edce9a4f2b7b97fa151d23de84146e02a0118617bc971 | 5140e2ee41d7630636525193e3564a635fe8bb9c4986824da1857b6b75039d65 |
| simple_vote/weak_labels.csv | 8fe6be34a14eb6276bb91f25a8b4a1497398c719c81d109e1f1a29596ebcc50f | 594f162a12421c1e07db1c693c239fb57c71a09c6a744b9d6a83b525cab426a3 |

</details>
