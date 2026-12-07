# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 3273 | 418 |
| LF 覆盖 | 10614 → 11069 | 1287 → 1349 |
| LF 新增 / 丢失覆盖 | 457 / 2 | 63 / 1 |
| 聚合输出 | 10383 → 10830 | 1255 → 1317 |
| 新增 / 丢失输出 | 514 / 67 | 69 / 7 |
| 预测变化样本 | 582 | 76 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 546 → 608 | 75 → 82 |
| 概率变化样本 | 695 | 94 |
| 最大概率差的均值 | 0.013692 | 0.015009 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.16% | 47.20% |
| 全量 Macro-F1 | 60.14% | 61.80% |

验证集：修复 53 · 退化 2 · 新增误标 16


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
| simple_vote/metrics.json | 98bc9b07c2d9e6ece60cfb663e67c4edada4d2f1ad5a22f071a6663d25f915fe | 2ef15934fb955102be2dfdcc1b11396c9a3681d02a95b2e3b06e6bda0fc3c14d |
| results/lf_votes.csv | eab28048e5c359e137f4654a6ae603191e496f4fc6f285448b2b6a820a1701a0 | 3c4f5fa5b3cfd4d7fa48b8d7d85fe082b9f67c14678c0a75f7a6d9c128b13e62 |
| simple_vote/weak_labels.csv | 7584959baae12477d31692852eb20ca5e2170e0bffaa9fe16077437d662f7344 | 25947cfb174ca163baea8c5d5da2c3c514abf41636fe54271cc56d42df19a663 |

</details>
