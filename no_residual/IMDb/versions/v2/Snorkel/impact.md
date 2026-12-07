# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6381 | 811 |
| LF 覆盖 | 2815 → 7612 | 337 → 950 |
| LF 新增 / 丢失覆盖 | 4797 / 0 | 613 / 0 |
| 聚合输出 | 2815 → 7612 | 337 → 950 |
| 新增 / 丢失输出 | 4797 / 0 | 613 / 0 |
| 预测变化样本 | 4901 | 626 |
| 类别翻转 | 104 | 13 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 234 | 13 → 39 |
| 概率变化样本 | 7612 | 950 |
| 最大概率差的均值 | 0.136383 | 0.138917 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.08% | 34.12% |
| 全量 Macro-F1 | 21.29% | 48.89% |

验证集：修复 552 · 退化 1 · 新增误标 74


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_contrast_tail_verdict | 4130 | 543 |
| lf_neg_verdict_lexicon | 1999 | 262 |
| lf_net_polarity_tail_weight | 1548 | 203 |
| lf_pos_affection_rewatch | 638 | 74 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bfd2da8951ebdea3b46487c66cd90b1c7a05139f8c8a10b7439ae82d79567212 | fe6e58828d5fdb27766e74a9b9a1052a0a1eb3ccaf51a7013197833f337347c4 |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | 6d44c2ea26abe13c8dfd2636d9b6cdad198dc333f4cd235634198cb523c12c35 |
| Snorkel/weak_labels.csv | 0f2c144ddc167503e13cb1a07d68ed5f96c42434f1a46391cead2a601d9d93b9 | 49d2202bece6a55d9de6106af7ea855935b4f0ac3d5e67eb2394aaa94d276c51 |

</details>
