# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 199 | 46 |
| LF 覆盖 | 889 → 886 | 264 → 268 |
| LF 新增 / 丢失覆盖 | 19 / 22 | 7 / 3 |
| 聚合输出 | 889 → 886 | 264 → 268 |
| 新增 / 丢失输出 | 19 / 22 | 7 / 3 |
| 预测变化样本 | 48 | 10 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 86 → 38 | 16 → 8 |
| 概率变化样本 | 604 | 173 |
| 最大概率差的均值 | 0.032426 | 0.036542 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 83.77% | 85.06% |
| 全量 Macro-F1 | 90.51% | 91.28% |

验证集：修复 7 · 退化 3 · 新增误标 0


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
| Snorkel/metrics.json | fd3f8d0874788efeb93ff8efdfc8a2369c524d121b63912652c4ecfc05d1bdec | 989ad1d837b6468bacd791f927e20a147edf4a66c14d989695de20be5dbd0a4a |
| results/lf_votes.csv | 84f2f9536a1957ff7878bd499fca321e8bbd69306ec3ab3b3575790d2a586015 | 689b5a0971a8e29770664c6c38db417209477a26652539cd0fa867126ecd2875 |
| Snorkel/weak_labels.csv | 54e972849d42573051e537b63d09b6585728e6bf22447acf20829eb3a4a4394d | 1dcbc4cd8ba080b14a34896791229dc5544e88b89c8c4239b3834177c2d29b65 |

</details>
