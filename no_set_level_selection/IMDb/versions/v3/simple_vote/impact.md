# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5972 | 745 |
| LF 覆盖 | 9331 → 10614 | 1134 → 1287 |
| LF 新增 / 丢失覆盖 | 1283 / 0 | 153 / 0 |
| 聚合输出 | 9145 → 10383 | 1114 → 1255 |
| 新增 / 丢失输出 | 1367 / 129 | 159 / 18 |
| 预测变化样本 | 1515 | 179 |
| 类别翻转 | 19 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 292 → 546 | 38 → 75 |
| 概率变化样本 | 1689 | 206 |
| 最大概率差的均值 | 0.037769 | 0.036143 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.32% | 45.16% |
| 全量 Macro-F1 | 55.74% | 60.14% |

验证集：修复 131 · 退化 10 · 新增误标 30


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
| simple_vote/metrics.json | ed6303cd3d7670c4028468a12e238135f0577416f538cf46c5c9e28821c27292 | 98bc9b07c2d9e6ece60cfb663e67c4edada4d2f1ad5a22f071a6663d25f915fe |
| results/lf_votes.csv | 90e95745ab4db8ea05988b86468d456950af257f1244a8fd3c897aa61f325f7d | eab28048e5c359e137f4654a6ae603191e496f4fc6f285448b2b6a820a1701a0 |
| simple_vote/weak_labels.csv | 2dba7de588e3adc6b4f22adc677ac53cdc24421d55387525ecf9e88aa7147e1d | 7584959baae12477d31692852eb20ca5e2170e0bffaa9fe16077437d662f7344 |

</details>
