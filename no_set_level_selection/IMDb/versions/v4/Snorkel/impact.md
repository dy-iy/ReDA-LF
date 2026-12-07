# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 3273 | 418 |
| LF 覆盖 | 10614 → 11069 | 1287 → 1349 |
| LF 新增 / 丢失覆盖 | 457 / 2 | 63 / 1 |
| 聚合输出 | 10614 → 11069 | 1287 → 1349 |
| 新增 / 丢失输出 | 457 / 2 | 63 / 1 |
| 预测变化样本 | 565 | 86 |
| 类别翻转 | 106 | 22 |
| 投票未变但聚合预测变化 | 52 | 7 |
| LF 冲突 | 546 → 608 | 75 → 82 |
| 概率变化样本 | 7838 | 980 |
| 最大概率差的均值 | 0.025922 | 0.030605 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.32% | 47.56% |
| 全量 Macro-F1 | 59.83% | 61.74% |

验证集：修复 64 · 退化 8 · 新增误标 21


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 332 | 42 |
| lf_pos_craft_praise_lex | 1583 | 194 |
| lf_neg_craft_pacing_lex | 721 | 102 |
| lf_pos_lasting_impact_lex | 714 | 84 |
| lf_pos_flawed_but_worth | 242 | 33 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | efc12b3cb66b29e7c05c4d5f83396b2545028a1d94ab404d687e5101b834f88c | a5a7c1c123c7d1d6a782ea142a5412bf5fd4fe23523c79bbf24d70be9424b591 |
| results/lf_votes.csv | eab28048e5c359e137f4654a6ae603191e496f4fc6f285448b2b6a820a1701a0 | 3c4f5fa5b3cfd4d7fa48b8d7d85fe082b9f67c14678c0a75f7a6d9c128b13e62 |
| Snorkel/weak_labels.csv | 8697e7b2dc4e37a39f023f98017461c3b1067d997d5ebbce0c4c476479823615 | d06e3d14bdad0a614e2407d8467a61ed17d0be4db1a9ef051350cd8c3d30217c |

</details>
