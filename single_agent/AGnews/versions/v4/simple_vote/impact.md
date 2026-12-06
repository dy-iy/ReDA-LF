# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 33165 | 4280 |
| LF 覆盖 | 69015 → 76660 | 8305 → 9401 |
| LF 新增 / 丢失覆盖 | 12071 / 4426 | 1695 / 599 |
| 聚合输出 | 64986 → 69527 | 7817 → 8516 |
| 新增 / 丢失输出 | 13397 / 8856 | 1840 / 1141 |
| 预测变化样本 | 24147 | 3204 |
| 类别翻转 | 1894 | 223 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6673 → 11512 | 769 → 1380 |
| 概率变化样本 | 29228 | 3878 |
| 最大概率差的均值 | 0.186886 | 0.200974 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.59% | 60.33% |
| 全量 Macro-F1 | 67.20% | 70.28% |

验证集：修复 1467 · 退化 898 · 新增误标 577


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 9826 | 1468 |
| lf_sports_results | 7529 | 931 |
| lf_business_earnings | 7741 | 934 |
| lf_business_economy | 6234 | 631 |
| lf_technology_science | 9229 | 1219 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 81c7f4453dc8c8d94547a3e5f6f389076a1730f0935c27be94a016066dc940e1 | b011b7a7a3f31f4efbe46464cd7d9623165629080d9b79ac06b4387154bdd067 |
| results/lf_votes.csv | bfea6b8170b83ac3f5e96bcc4d89ac51de8d9f9bbb1dfb3a2b0eed6062aeb3b9 | e0100d641f6b05ecafb6c8b9e16d1c4beceaa2082a076442c0bbf36da3063008 |
| simple_vote/weak_labels.csv | c7a55007704b483de4de4bc12db89acc18f57dd35e201403500fe5ac7d0e566e | 15944b62947c308970ea254587e09f92f6fb36ccea6a8423abf27a7400a8f088 |

</details>
