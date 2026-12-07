# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 8617 | 1057 |
| LF 覆盖 | 2815 → 9331 | 337 → 1134 |
| LF 新增 / 丢失覆盖 | 6516 / 0 | 797 / 0 |
| 聚合输出 | 2771 → 9145 | 324 → 1114 |
| 新增 / 丢失输出 | 6448 / 74 | 799 / 9 |
| 预测变化样本 | 6531 | 810 |
| 类别翻转 | 9 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 292 | 13 → 38 |
| 概率变化样本 | 6578 | 812 |
| 最大概率差的均值 | 0.163284 | 0.160647 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.68% | 40.32% |
| 全量 Macro-F1 | 20.68% | 55.74% |

验证集：修复 717 · 退化 1 · 新增误标 84


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_net_polarity | 3959 | 453 |
| lf_neg_net_polarity | 2704 | 369 |
| lf_pos_verdict_phrase | 2084 | 220 |
| lf_neg_verdict_phrase | 1737 | 218 |
| lf_contrast_tail_negative | 595 | 96 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 214c580283b09988f1e51972bcc8037c0a03f13d05c054b39110d415c40fccea | ed6303cd3d7670c4028468a12e238135f0577416f538cf46c5c9e28821c27292 |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | 90e95745ab4db8ea05988b86468d456950af257f1244a8fd3c897aa61f325f7d |
| simple_vote/weak_labels.csv | 5b194fca1e687d65a15177fd30f3f038d89604534fe7ff0cef1f4bf84630c113 | 2dba7de588e3adc6b4f22adc677ac53cdc24421d55387525ecf9e88aa7147e1d |

</details>
