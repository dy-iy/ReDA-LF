# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 100 |
| 投票变化样本 | 7105 | 9 |
| LF 覆盖 | 54427 → 54068 | 67 → 69 |
| LF 新增 / 丢失覆盖 | 1064 / 1423 | 4 / 2 |
| 聚合输出 | 52575 → 52209 | 62 → 65 |
| 新增 / 丢失输出 | 1358 / 1724 | 5 / 2 |
| 预测变化样本 | 3105 | 7 |
| 类别翻转 | 23 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2745 → 2743 | 6 → 6 |
| 概率变化样本 | 3233 | 7 |
| 最大概率差的均值 | 0.021942 | 0.046667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.00% | 60.00% |
| 全量 Macro-F1 | 65.78% | 71.39% |

验证集：修复 5 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_earnings | 1792 | 2 |
| lf_technology_science | 2138 | 1 |
| lf_tech_research_science | 1874 | 3 |
| lf_world_official_international | 977 | 1 |
| lf_tech_chip_hardware | 1394 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 663dfff9eab493034809e5892d6fc176ee699f1c00829b0fb36985d884d5b52e | 8c8350702fef19b6a501f37491d23961d8b4e7578e6a11e1c1c142f61a910916 |
| results/lf_votes.csv | 5140e2ee41d7630636525193e3564a635fe8bb9c4986824da1857b6b75039d65 | b56b90a652c66419243f3315f64a171a73f586ce49a26d39c269d1eeb3bbb1cf |
| simple_vote/weak_labels.csv | 594f162a12421c1e07db1c693c239fb57c71a09c6a744b9d6a83b525cab426a3 | 550fe2dd4a6c0bb8e78113ceb560cdd6eada9ac37a9604fc822b89930e0a1045 |

</details>
