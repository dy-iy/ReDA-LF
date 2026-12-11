# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1199 | 179 |
| LF 覆盖 | 8318 → 8183 | 1200 → 1177 |
| LF 新增 / 丢失覆盖 | 330 / 465 | 48 / 71 |
| 聚合输出 | 8318 → 8183 | 1200 → 1177 |
| 新增 / 丢失输出 | 330 / 465 | 48 / 71 |
| 预测变化样本 | 1857 | 276 |
| 类别翻转 | 1062 | 157 |
| 投票未变但聚合预测变化 | 952 | 140 |
| LF 冲突 | 113 → 134 | 19 → 27 |
| 概率变化样本 | 7660 | 1110 |
| 最大概率差的均值 | 0.034351 | 0.039056 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.45% | 49.70% |
| 全量 Macro-F1 | 42.49% | 51.81% |

验证集：修复 160 · 退化 55 · 新增误标 45


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_res_zero_neutral_short_question | 139 | 26 |
| lf_res_zero_casual_banter | 606 | 80 |
| lf_add_violence_slur_target | 409 | 67 |
| lf_add_dehumanize_copula | 73 | 7 |
| lf_add_men_targeted_critique | 20 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0f4d6e718102f57298e94eeb953e99e5f6e94a5f2811f54550cdb7cc8032f47a | fc213aad7bbff2cda20a5e2f69280df23811cd3d46dc65bd26b8bfbd95934fbd |
| results/lf_votes.csv | dde69edfcc56e3fa9513bda9e148468037fc2a8b3581286151ebe79dea1de405 | fb9d9794b540e6fadaa9ef8600b0c65c17531012f92537369cdf5a85870fd4c0 |
| Snorkel/weak_labels.csv | fa8ad7e05b7f294a24eced31db08f00bf5c4a97c26c56e8879f75ff64bfac1b0 | 2b4f31e279a7b57e86102e7f1408a31403817d342e7197b440203abce7959ff9 |

</details>
