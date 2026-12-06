# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 200 |
| 投票变化样本 | 62 | 17 |
| LF 覆盖 | 562 → 578 | 120 → 125 |
| LF 新增 / 丢失覆盖 | 16 / 0 | 5 / 0 |
| 聚合输出 | 557 → 573 | 117 → 123 |
| 新增 / 丢失输出 | 17 / 1 | 6 / 0 |
| 预测变化样本 | 18 | 6 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 15 | 4 → 4 |
| 概率变化样本 | 22 | 6 |
| 最大概率差的均值 | 0.007152 | 0.013333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.50% | 59.50% |
| 全量 Macro-F1 | 71.54% | 74.00% |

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
| simple_vote/metrics.json | 2b117b441349573b2ad2dc777fc835f5d4d700e36c6b9becb7f9d6533d8e8fbd | d9dca071a8e6f1cc76f903b66a091b0bfc4122c4b2bbb3bac974afc08fe24b8b |
| results/lf_votes.csv | 8e5ee98e0fd9bf59517489ee89a83dd922d8ed5111da1a733c1544847a749aa8 | 24adda6745a62d16db8a734dfad245c4d424da84c73cdc0ebe0b8276d8fefcd1 |
| simple_vote/weak_labels.csv | 174b128d558df0be3f019eb6a19ae5384bdc5c16ec66a196fff2229762c9fc85 | e5e6e8b70f698cd4f9e67959e62c786bf6b7e8260c7823726de1ab6aee255eb0 |

</details>
