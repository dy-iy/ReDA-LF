# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 200 |
| 投票变化样本 | 2089 | 30 |
| LF 覆盖 | 8891 → 9037 | 97 → 103 |
| LF 新增 / 丢失覆盖 | 354 / 208 | 6 / 0 |
| 聚合输出 | 8752 → 8920 | 94 → 101 |
| 新增 / 丢失输出 | 426 / 258 | 8 / 1 |
| 预测变化样本 | 695 | 9 |
| 类别翻转 | 11 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 210 → 212 | 4 → 3 |
| 概率变化样本 | 737 | 10 |
| 最大概率差的均值 | 0.017181 | 0.022500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.50% | 45.50% |
| 全量 Macro-F1 | 56.21% | 60.16% |

验证集：修复 8 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_enjoyment | 30 | 2 |
| lf_pos_netpolarity_tail | 269 | 2 |
| lf_contrast_last_clause | 287 | 8 |
| lf_pos_charm_delight | 698 | 10 |
| lf_neg_avoid_imperative | 918 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | be24200109f2ef35db3d7877b043105d1c2204c05f78a22161eef48b30e8145f | b40d527e9c7f5b9cf2c7f152911b1ae3f4b22f475844422bfbf0abb525b8a7fa |
| results/lf_votes.csv | 3cc1432e15135ef1880d546df3766d6ceb57297ec9dafb11942a8616c0ab76cc | 29ad6f5cd6188bf1303f46bbf6275916aa6573724f929eefd448d99c06367254 |
| simple_vote/weak_labels.csv | 24ef81985984bd444e4ee37100471eb1624667ebc3def6d78de0c80a330c8a2a | 0c32763ceedfa7417f50cdfbd45058db8416bebd983b56febca83c24a72abd83 |

</details>
