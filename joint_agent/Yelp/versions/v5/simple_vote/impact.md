# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 1659 | 267 |
| LF 覆盖 | 19221 → 19453 | 2467 → 2503 |
| LF 新增 / 丢失覆盖 | 256 / 24 | 40 / 4 |
| 聚合输出 | 18733 → 18928 | 2406 → 2443 |
| 新增 / 丢失输出 | 281 / 86 | 46 / 9 |
| 预测变化样本 | 368 | 55 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1008 → 1062 | 131 → 134 |
| 概率变化样本 | 444 | 63 |
| 最大概率差的均值 | 0.006121 | 0.007042 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.47% | 57.26% |
| 全量 Macro-F1 | 67.38% | 67.88% |

验证集：修复 37 · 退化 7 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_return | 968 | 166 |
| lf_pos_contrast_resolve_positive | 290 | 53 |
| lf_neg_service_slow_repeat | 188 | 28 |
| lf_neg_hedged_dismissal | 150 | 15 |
| lf_neg_complaint_escalation | 99 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 08012da44c2b15c7dfd8bcb39bea17e4fa6b11b671ee1ae9e7f75c245fbe4fc7 | b0fd60fb1429cbb95cb942526563268e98e89956c49cfe3365037e905272115d |
| results/lf_votes.csv | acfec885c9cd34d4839c15b8860bc7d2647389db7d465fadfb5d4521702e0c6c | fdfa71b2cc11b7134bec9fe8d3a4ac3400775e4dd8f07e83af5a49c10692237c |
| simple_vote/weak_labels.csv | 211d1ba503c3b7a537909c994d1fc585be08326b4a916917a8b3b7c8564f4a07 | 9e121c66cfa94a328a755bf8b7ba64a64ceeb69df59aea75b96115eec22e8c9e |

</details>
