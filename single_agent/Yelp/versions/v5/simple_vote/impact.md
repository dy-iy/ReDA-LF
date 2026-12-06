# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 6267 | 849 |
| LF 覆盖 | 25859 → 24580 | 3271 → 3102 |
| LF 新增 / 丢失覆盖 | 29 / 1308 | 5 / 174 |
| 聚合输出 | 24690 → 23608 | 3117 → 2956 |
| 新增 / 丢失输出 | 699 / 1781 | 88 / 249 |
| 预测变化样本 | 2662 | 356 |
| 类别翻转 | 182 | 19 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4598 → 3656 | 605 → 504 |
| 概率变化样本 | 3939 | 524 |
| 最大概率差的均值 | 0.044999 | 0.046511 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 72.53% | 69.16% |
| 全量 Macro-F1 | 79.47% | 77.76% |

验证集：修复 57 · 退化 185 · 新增误标 50


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_service | 694 | 94 |
| lf_positive_return | 590 | 96 |
| lf_positive_general | 622 | 92 |
| lf_positive_food_experience | 4680 | 618 |
| lf_positive_atmosphere_and_convenience | 1094 | 133 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b8982e6dcac903b7da2446846ef1d2b7ac3da7dc870b09c4b96b5299dd0e4802 | 69afcbe899213e66b1a82752ce50312143129111d356b4d2d7fa698d6b3caa99 |
| results/lf_votes.csv | 522de28e3a3bf14615aad726bb7d7deecc7a81d71a055d165643f8fd043e2815 | 22cd096606d02dd5335d84f8e2c9fed6ebd62a986d8ce7e60941088ff484b023 |
| simple_vote/weak_labels.csv | 9ef0aaf175e171c830d36db0ca43786fa9503002818361c28131ca3b3294e7e9 | 61a6d3288deaee3bbd3c51fdee028b6b4a002e5a30a802d47e586860a8a0c043 |

</details>
