# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 200 |
| 投票变化样本 | 62 | 17 |
| LF 覆盖 | 562 → 578 | 120 → 125 |
| LF 新增 / 丢失覆盖 | 16 / 0 | 5 / 0 |
| 聚合输出 | 562 → 578 | 120 → 125 |
| 新增 / 丢失输出 | 16 / 0 | 5 / 0 |
| 预测变化样本 | 17 | 6 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 15 | 4 → 4 |
| 概率变化样本 | 271 | 67 |
| 最大概率差的均值 | 0.006507 | 0.014325 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 60.50% |
| 全量 Macro-F1 | 71.98% | 74.70% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_wallet_staking_tech_zero | 21 | 7 |
| lf_mentor_guidance_consensus | 25 | 7 |
| lf_hypothetical_price_target_zero | 20 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a9801c846a2588b12fc533ea796fdccd88c16f7bd1cdc7dde87c99a5854f360b | 0095005bef1ea1c50c73d1d28c5ab3702449719bd37b932c3d6ecd60158a21b1 |
| results/lf_votes.csv | 8e5ee98e0fd9bf59517489ee89a83dd922d8ed5111da1a733c1544847a749aa8 | 24adda6745a62d16db8a734dfad245c4d424da84c73cdc0ebe0b8276d8fefcd1 |
| Snorkel/weak_labels.csv | ab5aaf5e0f5f67f85afea12ccc40c66ef6dbc5e8bbf7ee52c71396e35df3c48a | 8c22ca14b74867cca3f1eb178b4687ddfe927ee6ad6382710b8f8e601ba15bb5 |

</details>
