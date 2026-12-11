# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 1659 | 267 |
| LF 覆盖 | 19221 → 19453 | 2467 → 2503 |
| LF 新增 / 丢失覆盖 | 256 / 24 | 40 / 4 |
| 聚合输出 | 19221 → 19453 | 2467 → 2503 |
| 新增 / 丢失输出 | 256 / 24 | 40 / 4 |
| 预测变化样本 | 338 | 49 |
| 类别翻转 | 58 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1008 → 1062 | 131 → 134 |
| 概率变化样本 | 6775 | 841 |
| 最大概率差的均值 | 0.006772 | 0.007540 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.42% | 57.18% |
| 全量 Macro-F1 | 66.49% | 66.98% |

验证集：修复 36 · 退化 7 · 新增误标 9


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
| Snorkel/metrics.json | 625d5de8c1205afdc5117333bf0fed03af3dca77dacce0c48bc67bffcec41a2d | 5431f6389e3e047e7b5bb3dc46e1ed2ed256fd64d3ba6a06a95e79e7e1355274 |
| results/lf_votes.csv | acfec885c9cd34d4839c15b8860bc7d2647389db7d465fadfb5d4521702e0c6c | fdfa71b2cc11b7134bec9fe8d3a4ac3400775e4dd8f07e83af5a49c10692237c |
| Snorkel/weak_labels.csv | 1535f5aec5cdd32364af2c5ebe591f83ed356ceab092731a09aa6554d026e75a | 57f3cd64f23a2ea80bc94457aa132c7b5a38904199125e6400f1f3088fcdc71d |

</details>
