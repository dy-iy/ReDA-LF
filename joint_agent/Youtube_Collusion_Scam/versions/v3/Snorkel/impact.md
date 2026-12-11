# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 417 | 113 |
| LF 覆盖 | 852 → 889 | 262 → 264 |
| LF 新增 / 丢失覆盖 | 54 / 17 | 6 / 4 |
| 聚合输出 | 852 → 889 | 262 → 264 |
| 新增 / 丢失输出 | 54 / 17 | 6 / 4 |
| 预测变化样本 | 150 | 24 |
| 类别翻转 | 79 | 14 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 132 → 86 | 40 → 16 |
| 概率变化样本 | 691 | 190 |
| 最大概率差的均值 | 0.087072 | 0.091529 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.57% | 83.77% |
| 全量 Macro-F1 | 85.15% | 90.51% |

验证集：修复 18 · 退化 2 · 新增误标 2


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
| Snorkel/metrics.json | 39734909b77e50d861368bd5f58d66069175ac4e0c90449c8cdd617efbd39e07 | fd3f8d0874788efeb93ff8efdfc8a2369c524d121b63912652c4ecfc05d1bdec |
| results/lf_votes.csv | 22e9667d6bbfb9c2ab65ffed5d431574a193866af8d9e113f055b3654758a29d | 84f2f9536a1957ff7878bd499fca321e8bbd69306ec3ab3b3575790d2a586015 |
| Snorkel/weak_labels.csv | 2915ed79fe247bc2b5281dac95a34e389169bacca73c4c8a636ecf16ee31fa67 | 54e972849d42573051e537b63d09b6585728e6bf22447acf20829eb3a4a4394d |

</details>
