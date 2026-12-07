# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1749 | 269 |
| LF 覆盖 | 2661 → 4154 | 394 → 609 |
| LF 新增 / 丢失覆盖 | 1493 / 0 | 218 / 3 |
| 聚合输出 | 2661 → 4154 | 394 → 609 |
| 新增 / 丢失输出 | 1493 / 0 | 218 / 3 |
| 预测变化样本 | 1865 | 281 |
| 类别翻转 | 372 | 60 |
| 投票未变但聚合预测变化 | 308 | 50 |
| LF 冲突 | 25 → 54 | 3 → 11 |
| 概率变化样本 | 4154 | 612 |
| 最大概率差的均值 | 0.026600 | 0.027702 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 16.05% | 26.60% |
| 全量 Macro-F1 | 23.23% | 39.20% |

验证集：修复 227 · 退化 16 · 新增误标 51


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_hostile_direct_slur | 297 | 41 |
| lf_not_sexist_short_neutral_reply | 1371 | 208 |
| lf_sexist_collective_devaluation | 84 | 18 |
| lf_not_sexist_url_report | 0 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 47c08e18fbbf9f87a9e745b21d93bd24d60eee95a4dbd997fe49e80c00847005 | 263a9d19c1c94e673af4c9cabd18548b466fe409d00f6bb46b0573c183f01b06 |
| results/lf_votes.csv | 518e7dafd5c60d8055c9ee13e53e75c4939f0af52e6db996dd8ed624f1d26ee0 | fe40eb5d1cb087f3190d62fb1fe7eb190ce909c383449b160e85341027abaf86 |
| Snorkel/weak_labels.csv | eef3e68c3ccb98121ed3ec2042ef23a58c30d0b0b3b5cfc797fe8227194ea9d9 | e0bb0c6b56963e997a0b155107d61aa13734d6bbe064402b7f79fba2a231d009 |

</details>
