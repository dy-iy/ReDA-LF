# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 413 | 69 |
| LF 覆盖 | 2394 → 2661 | 354 → 394 |
| LF 新增 / 丢失覆盖 | 289 / 22 | 46 / 6 |
| 聚合输出 | 2394 → 2661 | 354 → 394 |
| 新增 / 丢失输出 | 289 / 22 | 46 / 6 |
| 预测变化样本 | 403 | 63 |
| 类别翻转 | 92 | 11 |
| 投票未变但聚合预测变化 | 38 | 3 |
| LF 冲突 | 29 → 25 | 5 → 3 |
| 概率变化样本 | 2683 | 400 |
| 最大概率差的均值 | 0.005377 | 0.006297 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 14.35% | 16.05% |
| 全量 Macro-F1 | 20.46% | 23.23% |

验证集：修复 43 · 退化 9 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_report | 17 | 3 |
| lf_sexist_demeaning_trait | 28 | 8 |
| lf_sexist_absolute_generalization | 103 | 18 |
| lf_not_sexist_casual_banter | 254 | 38 |
| lf_sexist_violence_deserving | 20 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0a82ff6cc328d55d8e56e422af680176d5e1c6db32ebed043561020274f34ca1 | 47c08e18fbbf9f87a9e745b21d93bd24d60eee95a4dbd997fe49e80c00847005 |
| results/lf_votes.csv | 26de70ae695cda1f26d65a8cf0ca8e8d895c9d540bf73667df02f53cbbba0764 | 518e7dafd5c60d8055c9ee13e53e75c4939f0af52e6db996dd8ed624f1d26ee0 |
| Snorkel/weak_labels.csv | 046df058d311a58525f038034c5749a32ef5c498b54c2e1c1bb42fcc46e094b9 | eef3e68c3ccb98121ed3ec2042ef23a58c30d0b0b3b5cfc797fe8227194ea9d9 |

</details>
