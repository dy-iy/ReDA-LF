# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 8617 | 1057 |
| LF 覆盖 | 2815 → 9331 | 337 → 1134 |
| LF 新增 / 丢失覆盖 | 6516 / 0 | 797 / 0 |
| 聚合输出 | 2815 → 9331 | 337 → 1134 |
| 新增 / 丢失输出 | 6516 / 0 | 797 / 0 |
| 预测变化样本 | 6576 | 806 |
| 类别翻转 | 60 | 9 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 46 → 292 | 13 → 38 |
| 概率变化样本 | 9331 | 1134 |
| 最大概率差的均值 | 0.190448 | 0.186801 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.08% | 41.00% |
| 全量 Macro-F1 | 21.29% | 56.39% |

验证集：修复 723 · 退化 0 · 新增误标 83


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
| Snorkel/metrics.json | bfd2da8951ebdea3b46487c66cd90b1c7a05139f8c8a10b7439ae82d79567212 | 72e99833e3472fcfb3d1679b74ab613009ea78465bed956868f3ecc29371b34a |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | 90e95745ab4db8ea05988b86468d456950af257f1244a8fd3c897aa61f325f7d |
| Snorkel/weak_labels.csv | 0f2c144ddc167503e13cb1a07d68ed5f96c42434f1a46391cead2a601d9d93b9 | 9c2df997b728b7f478b8281726ad926b4c450ddcffc1740ef554adbd04a1404d |

</details>
