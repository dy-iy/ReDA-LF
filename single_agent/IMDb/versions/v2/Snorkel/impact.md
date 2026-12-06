# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 2659 | 348 |
| LF 覆盖 | 2815 → 4452 | 337 → 572 |
| LF 新增 / 丢失覆盖 | 1637 / 0 | 235 / 0 |
| 聚合输出 | 2815 → 4452 | 337 → 572 |
| 新增 / 丢失输出 | 1637 / 0 | 235 / 0 |
| 预测变化样本 | 1688 | 246 |
| 类别翻转 | 51 | 11 |
| 投票未变但聚合预测变化 | 15 | 6 |
| LF 冲突 | 46 → 117 | 13 → 18 |
| 概率变化样本 | 4452 | 572 |
| 最大概率差的均值 | 0.063234 | 0.066222 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.08% | 19.56% |
| 全量 Macro-F1 | 21.29% | 31.81% |

验证集：修复 197 · 退化 10 · 新增误标 49


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_direct_verdict | 536 | 65 |
| lf_positive_direct_verdict | 370 | 68 |
| lf_positive_personal_enjoyment | 670 | 78 |
| lf_negative_not_recommend | 528 | 75 |
| lf_positive_recommended | 722 | 85 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bfd2da8951ebdea3b46487c66cd90b1c7a05139f8c8a10b7439ae82d79567212 | 552b4f115c12dd06ce98f13380d6694e2f108b1a0b2a82808d7bfbbe3c33cc40 |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | a9f4ae47655dd1a81c3545d24415ad183526ff4708511a0a30629b87296b806a |
| Snorkel/weak_labels.csv | 0f2c144ddc167503e13cb1a07d68ed5f96c42434f1a46391cead2a601d9d93b9 | 1043e0274ea6b3157ca985216f8b183a088cd49d1faf36f2ce810b01bf90cfbb |

</details>
