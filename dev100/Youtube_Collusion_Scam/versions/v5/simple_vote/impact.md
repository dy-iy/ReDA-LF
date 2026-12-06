# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 100 |
| 投票变化样本 | 120 | 19 |
| LF 覆盖 | 667 → 699 | 68 → 75 |
| LF 新增 / 丢失覆盖 | 32 / 0 | 7 / 0 |
| 聚合输出 | 662 → 694 | 68 → 75 |
| 新增 / 丢失输出 | 34 / 2 | 7 / 0 |
| 预测变化样本 | 36 | 7 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 16 | 1 → 1 |
| 概率变化样本 | 40 | 7 |
| 最大概率差的均值 | 0.014072 | 0.035000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 68.00% | 75.00% |
| 全量 Macro-F1 | 81.11% | 86.08% |

验证集：修复 7 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_altcoin_technical_debate_no_pitch | 57 | 14 |
| lf_market_cycle_timing_discussion_0 | 54 | 8 |
| lf_trading_manager_growth_testimonial | 16 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3f944a2bce71eb22d1fb4706867238702313c29a4c473b2f665f81a187edaa25 | abd1f536ab93afb3156190f0489a15486ffa7b4f2d92c3aa450ff02807bc9166 |
| results/lf_votes.csv | 5b843f8fc1ed39b34adf8686e59e71ab317324c4d46d7d8b952ae8cf1af7436f | 2ca8c9f6569c8628853d63e9828e43d8cc5c79ce6b368a639538e91d0ff13915 |
| simple_vote/weak_labels.csv | f381b3a733ee0709b562dde726865febc65d21f46d26414dd8c99340b0a429b4 | 5a2899ff43a26eecb11a1a87df5e547b52c7ef37430395ed3b63987fc00a3053 |

</details>
