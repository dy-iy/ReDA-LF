# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 199 | 46 |
| LF 覆盖 | 889 → 886 | 264 → 268 |
| LF 新增 / 丢失覆盖 | 19 / 22 | 7 / 3 |
| 聚合输出 | 835 → 864 | 255 → 265 |
| 新增 / 丢失输出 | 54 / 25 | 13 / 3 |
| 预测变化样本 | 79 | 16 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 86 → 38 | 16 → 8 |
| 概率变化样本 | 102 | 19 |
| 最大概率差的均值 | 0.034355 | 0.027760 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.49% | 84.74% |
| 全量 Macro-F1 | 89.41% | 91.46% |

验证集：修复 13 · 退化 3 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_organic_market_debate_lexicon | 102 | 22 |
| lf_wallet_staking_support_no_pitch | 61 | 17 |
| lf_private_channel_testimonial_chain | 38 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 816b2db958b81d2d1ccb80b3e59009bd5e2e2fd6914d703b501d5da986503cb5 | 00c7206eb98bac53727d842875f33fa44e71c6b3778300550dfb8955383a8356 |
| results/lf_votes.csv | 84f2f9536a1957ff7878bd499fca321e8bbd69306ec3ab3b3575790d2a586015 | 689b5a0971a8e29770664c6c38db417209477a26652539cd0fa867126ecd2875 |
| simple_vote/weak_labels.csv | 8242caa8eec2ceac0651e8fe620e6663c3e58df992a6a747439f760cc2a04533 | 362e1bfd59ef0597747ec1486118472aaddd7cf3487fbb8d5a44036e865c74de |

</details>
