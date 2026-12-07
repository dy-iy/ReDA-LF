# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 11448 | 1414 |
| LF 覆盖 | 46059 → 51189 | 5411 → 6031 |
| LF 新增 / 丢失覆盖 | 5871 / 741 | 699 / 79 |
| 聚合输出 | 44048 → 49542 | 5143 → 5808 |
| 新增 / 丢失输出 | 6508 / 1014 | 771 / 106 |
| 预测变化样本 | 7529 | 877 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3182 → 2549 | 379 → 311 |
| 概率变化样本 | 7901 | 915 |
| 最大概率差的均值 | 0.056918 | 0.053208 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.24% | 42.68% |
| 全量 Macro-F1 | 51.63% | 57.38% |

验证集：修复 710 · 退化 57 · 新增误标 61


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_technology_computing | 3195 | 358 |
| lf_sports_leagues_teams | 5463 | 674 |
| lf_sports_roles_moves | 2121 | 268 |
| lf_sports_match_narrative | 1556 | 202 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c8b176f3e64d0b0d0b3d16d140e32b2d5f3670fe6259f9930053f1be4bec036e | 358b77822c276cc2b8bbdab10320d040bcc6f5df107d3c2b95b81088897d2751 |
| results/lf_votes.csv | 1c1d307704152d1191ecb3e75f39d66af42e5bf1f41d5afd3ac2d1fabb778f18 | 0b2ac53f3120699b76a6c6c8bc8320ea346dab0274219241f021809bf88f49cd |
| simple_vote/weak_labels.csv | 50afe9417046ff2a588980e8013a2355d5e1d36670c6b2af8ab5a12f9f32c9c8 | 1f22bbc11a1696c2810bd2cbbc658e6d5ee4b583f8aed76506c03b5544a2e020 |

</details>
