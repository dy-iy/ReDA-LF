# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 200 |
| 投票变化样本 | 9545 | 87 |
| LF 覆盖 | 11535 → 14625 | 126 → 150 |
| LF 新增 / 丢失覆盖 | 3290 / 200 | 25 / 1 |
| 聚合输出 | 11535 → 14625 | 126 → 150 |
| 新增 / 丢失输出 | 3290 / 200 | 25 / 1 |
| 预测变化样本 | 3724 | 31 |
| 类别翻转 | 234 | 5 |
| 投票未变但聚合预测变化 | 55 | 1 |
| LF 冲突 | 831 → 1762 | 12 → 24 |
| 概率变化样本 | 12955 | 128 |
| 最大概率差的均值 | 0.083337 | 0.074498 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.00% | 65.00% |
| 全量 Macro-F1 | 67.29% | 74.28% |

验证集：修复 22 · 退化 2 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_netpolarity_tail | 1626 | 19 |
| lf_pos_mixed_tail_verdict | 8704 | 79 |
| lf_neg_waste_boredom_net | 332 | 3 |
| lf_neg_defect_phrase_net | 121 | 2 |
| lf_pos_craft_praise_net | 808 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 147478ebce4d8ecb19a12f98728c25982bfaa15742e5e06e48ef649f7d661391 | 8ab6e0bc2486cc7869a1f2644cbd408325728361bea4d88eb1432e3c9352b728 |
| results/lf_votes.csv | d239d099d6f195f085936d56f2155a11c69033eecc4c4295b1725091b45b1439 | 16d3e3c4d0a4647f2d3b1e2bb26057e54e545fc58dae02114c88d951ef0f70f1 |
| Snorkel/weak_labels.csv | da481ec6f2775140faab26e895e97209b3d800d07916e2562fa925ae19aeb381 | d33f5afad3195e6d39f8d11639697d097a0bcf0866734b1200d9ca4de204d278 |

</details>
