# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 3187 | 342 |
| LF 覆盖 | 266 → 3278 | 30 → 350 |
| LF 新增 / 丢失覆盖 | 3012 / 0 | 320 / 0 |
| 聚合输出 | 266 → 3278 | 30 → 350 |
| 新增 / 丢失输出 | 3012 / 0 | 320 / 0 |
| 预测变化样本 | 3180 | 338 |
| 类别翻转 | 168 | 18 |
| 投票未变但聚合预测变化 | 79 | 7 |
| LF 冲突 | 0 → 11 | 0 → 1 |
| 概率变化样本 | 3278 | 350 |
| 最大概率差的均值 | 0.138580 | 0.139375 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.40% | 69.40% |
| 全量 Macro-F1 | 2.58% | 84.62% |

验证集：修复 335 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_no_digit_private | 2598 | 272 |
| lf_spam_paid_subscription | 362 | 44 |
| lf_ham_daily_personal | 489 | 54 |
| lf_ham_greeting_courtesy | 420 | 39 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d43943492cd0a62aabf25388e485fc229b3e4a3c96e84f3c3d35cd7dfe3fceab | 7525209040f97c47d400c32d32bfd36e04759e81e100425f056b677b83928504 |
| results/lf_votes.csv | 4419c3ace81edd693fd8a1a9be4e312190e756a7cfdc116d3d2c14eaf433655e | 2449e3d9ea5a7b61f167d609fc1979a99c63b4d14a23955bec138ad70afdf827 |
| Snorkel/weak_labels.csv | b20323553287591a5f20eb6a671d224da4ff0fa8847cad5c404f94caa3d22880 | 3421745853b0b950c263636d3eed012337e21af18a6dac9fbb2eb077f40c63d6 |

</details>
