# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 20 | 3 |
| LF 覆盖 | 1018 → 1017 | 87 → 86 |
| LF 新增 / 丢失覆盖 | 0 / 1 | 0 / 1 |
| 聚合输出 | 1006 → 992 | 86 → 86 |
| 新增 / 丢失输出 | 3 / 17 | 1 / 1 |
| 预测变化样本 | 20 | 2 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 35 → 32 | 1 → 0 |
| 概率变化样本 | 20 | 2 |
| 最大概率差的均值 | 0.002768 | 0.008333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.83% | 71.67% |
| 全量 Macro-F1 | 82.64% | 83.60% |

验证集：修复 1 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_emotional_no_promo | 20 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 88ccb19650ea797a21e0ceb32478fb0a6b88b2aa177a91416c88ca0e95474432 | 4c9ec58f7f20102851adf258f1085cea90970009378fecf28c70a5ed44a1c95f |
| results/lf_votes.csv | 2cb0cbf8d02a50033db1a95d56c78ca90750dd69b8c55b2eef06bfc530dd538a | f37aa528f5c0fee57b3289fb6d079147cd902d31168a95788a8ee720d51f71cf |
| simple_vote/weak_labels.csv | 168ebb1f86f04fdae1d858c58971c514f3bf9d5159a59245c05b580cf9b34138 | 8315ca86a2dbf96540c524f5bbe0566cba58ff37db8b4f815d6da8aad3bc4f0c |

</details>
