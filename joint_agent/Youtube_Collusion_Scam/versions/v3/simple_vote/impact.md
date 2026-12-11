# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 417 | 113 |
| LF 覆盖 | 852 → 889 | 262 → 264 |
| LF 新增 / 丢失覆盖 | 54 / 17 | 6 / 4 |
| 聚合输出 | 793 → 835 | 254 → 255 |
| 新增 / 丢失输出 | 101 / 59 | 11 / 10 |
| 预测变化样本 | 199 | 30 |
| 类别翻转 | 39 | 9 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 132 → 86 | 40 → 16 |
| 概率变化样本 | 270 | 60 |
| 最大概率差的均值 | 0.105865 | 0.084470 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 75.65% | 81.49% |
| 全量 Macro-F1 | 82.79% | 89.41% |

验证集：修复 20 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_organic_market_debate_lexicon | 163 | 47 |
| lf_collusion_solicitation_net_lexicon | 274 | 70 |
| lf_collusion_testimonial_net_lexicon | 213 | 78 |
| lf_obfuscated_investment_contact | 29 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6ce057f11d128bb71a2d892f44b0995b7b3b40990c3260e70fcc6f16942ca990 | 816b2db958b81d2d1ccb80b3e59009bd5e2e2fd6914d703b501d5da986503cb5 |
| results/lf_votes.csv | 22e9667d6bbfb9c2ab65ffed5d431574a193866af8d9e113f055b3654758a29d | 84f2f9536a1957ff7878bd499fca321e8bbd69306ec3ab3b3575790d2a586015 |
| simple_vote/weak_labels.csv | 6e312b113888b20751a06021f3fca34cf7c5ba94cdd0cc946cc42fafb897e659 | 8242caa8eec2ceac0651e8fe620e6663c3e58df992a6a747439f760cc2a04533 |

</details>
