# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 50 |
| 投票变化样本 | 224 | 18 |
| LF 覆盖 | 658 → 678 | 36 → 39 |
| LF 新增 / 丢失覆盖 | 20 / 0 | 3 / 0 |
| 聚合输出 | 658 → 678 | 36 → 39 |
| 新增 / 丢失输出 | 20 / 0 | 3 / 0 |
| 预测变化样本 | 40 | 4 |
| 类别翻转 | 20 | 1 |
| 投票未变但聚合预测变化 | 13 | 0 |
| LF 冲突 | 189 → 199 | 8 → 8 |
| 概率变化样本 | 477 | 27 |
| 最大概率差的均值 | 0.018672 | 0.032143 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.00% | 68.00% |
| 全量 Macro-F1 | 67.18% | 75.46% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_altcoin_compare_debate_no_solicit | 12 | 5 |
| lf_thirdparty_trader_help_praise | 197 | 12 |
| lf_loss_bait_with_trader_referral | 35 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 81da2bf722936f11cd2545a7018bc1d577c05f51cd0cfd9c11155a2b7de898b7 | 06c1e7106afbd3583924ad0368fa5a8d3f1548876299187e5413bd44d89ddbd0 |
| results/lf_votes.csv | 570b0418c3dd166d95883184e39b4d252ab8ee0ea16c41be15f037d6ff4fe0cd | aa4fb75f5d30139b0c80352e8f7286db9ffd848f0ed5ef886e2544a1c849e4d7 |
| Snorkel/weak_labels.csv | 33dfa37d36af0f15c77ce67c846c1cfd0badbc513a53f95a1931d6a738982ffd | d6bcea91b0ed278280b8f1e2bee93d439a9658a974e4741b09f635f0292ec5b9 |

</details>
