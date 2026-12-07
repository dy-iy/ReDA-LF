# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5972 | 745 |
| LF 覆盖 | 9331 → 10614 | 1134 → 1287 |
| LF 新增 / 丢失覆盖 | 1283 / 0 | 153 / 0 |
| 聚合输出 | 9331 → 10614 | 1134 → 1287 |
| 新增 / 丢失输出 | 1283 / 0 | 153 / 0 |
| 预测变化样本 | 1549 | 184 |
| 类别翻转 | 266 | 31 |
| 投票未变但聚合预测变化 | 37 | 3 |
| LF 冲突 | 292 → 546 | 38 → 75 |
| 概率变化样本 | 9412 | 1139 |
| 最大概率差的均值 | 0.061223 | 0.059315 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.00% | 45.32% |
| 全量 Macro-F1 | 56.39% | 59.83% |

验证集：修复 133 · 退化 25 · 新增误标 51


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_tail_verdict_lex | 1714 | 239 |
| lf_neg_dismissal_pattern | 1161 | 155 |
| lf_pos_tail_verdict_lex | 1932 | 233 |
| lf_neg_critique_density_lex | 557 | 74 |
| lf_pos_endorsement_pattern | 2623 | 292 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 72e99833e3472fcfb3d1679b74ab613009ea78465bed956868f3ecc29371b34a | efc12b3cb66b29e7c05c4d5f83396b2545028a1d94ab404d687e5101b834f88c |
| results/lf_votes.csv | 90e95745ab4db8ea05988b86468d456950af257f1244a8fd3c897aa61f325f7d | eab28048e5c359e137f4654a6ae603191e496f4fc6f285448b2b6a820a1701a0 |
| Snorkel/weak_labels.csv | 9c2df997b728b7f478b8281726ad926b4c450ddcffc1740ef554adbd04a1404d | 8697e7b2dc4e37a39f023f98017461c3b1067d997d5ebbce0c4c476479823615 |

</details>
