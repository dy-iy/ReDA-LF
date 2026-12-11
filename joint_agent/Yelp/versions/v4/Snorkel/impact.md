# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 8609 | 1105 |
| LF 覆盖 | 18462 → 19221 | 2367 → 2467 |
| LF 新增 / 丢失覆盖 | 1083 / 324 | 148 / 48 |
| 聚合输出 | 18462 → 19221 | 2367 → 2467 |
| 新增 / 丢失输出 | 1083 / 324 | 148 / 48 |
| 预测变化样本 | 1792 | 250 |
| 类别翻转 | 385 | 54 |
| 投票未变但聚合预测变化 | 13 | 1 |
| LF 冲突 | 1098 → 1008 | 142 → 131 |
| 概率变化样本 | 10935 | 1324 |
| 最大概率差的均值 | 0.042419 | 0.045147 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 52.45% | 56.42% |
| 全量 Macro-F1 | 61.70% | 66.49% |

验证集：修复 174 · 退化 23 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_tail_recommend | 1318 | 164 |
| lf_neg_final_verdict | 2691 | 337 |
| lf_neg_service_narrative | 1009 | 123 |
| lf_pos_enthusiasm | 4325 | 579 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 714330dd4a0d0d9b7a20e677c547eff90e345d1a51c7a016a66124e0025b2619 | 625d5de8c1205afdc5117333bf0fed03af3dca77dacce0c48bc67bffcec41a2d |
| results/lf_votes.csv | 6abbf403b8bb434a393f49f62ac9bb45b40800dd4bf1efd880a3d045470a8964 | acfec885c9cd34d4839c15b8860bc7d2647389db7d465fadfb5d4521702e0c6c |
| Snorkel/weak_labels.csv | 1e0d3f30d50ecc072a3639cdcc2b19189c15c2d0f8bb87c4d8492c1ac9a1ab03 | 1535f5aec5cdd32364af2c5ebe591f83ed356ceab092731a09aa6554d026e75a |

</details>
