# v5 → v6 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 8480 | 1097 |
| LF 覆盖 | 19573 → 20704 | 2553 → 2675 |
| LF 新增 / 丢失覆盖 | 1153 / 22 | 124 / 2 |
| 聚合输出 | 18753 → 19872 | 2451 → 2579 |
| 新增 / 丢失输出 | 1368 / 249 | 155 / 27 |
| 预测变化样本 | 1619 | 182 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2296 → 2653 | 296 → 336 |
| 概率变化样本 | 2529 | 301 |
| 最大概率差的均值 | 0.026438 | 0.022511 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.84% | 61.79% |
| 全量 Macro-F1 | 70.89% | 73.06% |

验证集：修复 127 · 退化 15 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_dismissal_pattern | 88 | 12 |
| lf_neg_mixed_net_negative | 2627 | 292 |
| lf_neg_phone_billing_dispute | 267 | 36 |
| lf_pos_tail_net_praise | 5261 | 728 |
| lf_neg_final_verdict_lexicon | 871 | 99 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 59efa6efc70c7ee0635d6233b06e65d13696690fbc67e08d4d4959f2a5daa471 | 99cd20640d60f87907b640b23b942280e1652b462efc7e95a87892fe980ccede |
| results/lf_votes.csv | e43401008bded48b1e13775d0eb7ab9c5ff7f384f4b2e5372e4301b770a8f8bf | 75c18e7275ca18f3a8defd6c8ebde52320fc8bb9e431a0bc347184af16f8d393 |
| simple_vote/weak_labels.csv | e150b15f808357fa211b1af5cfea6c5552098e0a91a32936277e1a1a270ee220 | 2e7d3d6bf86a520e1363c7bd2fbe2f0e1f410e7970ccdb52d4f6192037ff480c |

</details>
