# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 50 |
| 投票变化样本 | 595 | 31 |
| LF 覆盖 | 309 → 658 | 18 → 36 |
| LF 新增 / 丢失覆盖 | 349 / 0 | 18 / 0 |
| 聚合输出 | 309 → 658 | 18 → 36 |
| 新增 / 丢失输出 | 349 / 0 | 18 / 0 |
| 预测变化样本 | 372 | 19 |
| 类别翻转 | 23 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 189 | 0 → 8 |
| 概率变化样本 | 535 | 27 |
| 最大概率差的均值 | 0.114352 | 0.143627 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.00% | 60.00% |
| 全量 Macro-F1 | 51.39% | 67.18% |

验证集：修复 13 · 退化 1 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_testimonial_net_lexicon | 429 | 24 |
| lf_price_target_debate_no_pitch | 326 | 15 |
| lf_private_channel_hook_cluster | 53 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9bf2c157c126de8f9e528a3de31a294f34b718e8a5775aab759e48d4a9431521 | 81da2bf722936f11cd2545a7018bc1d577c05f51cd0cfd9c11155a2b7de898b7 |
| results/lf_votes.csv | 12c1890ea7d4f3c09d735a54ffef6a5c395239b53e3b7b9ab3b45702eb7f707e | 570b0418c3dd166d95883184e39b4d252ab8ee0ea16c41be15f037d6ff4fe0cd |
| Snorkel/weak_labels.csv | fc49f6a909fb25b9328def9b9488a0f4400238ca89826c18613bf7308bfdc1d5 | 33dfa37d36af0f15c77ce67c846c1cfd0badbc513a53f95a1931d6a738982ffd |

</details>
