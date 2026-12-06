# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 23762 | 3047 |
| LF 覆盖 | 21446 → 25859 | 2745 → 3271 |
| LF 新增 / 丢失覆盖 | 4413 / 0 | 526 / 0 |
| 聚合输出 | 20313 → 24690 | 2604 → 3117 |
| 新增 / 丢失输出 | 5008 / 631 | 604 / 91 |
| 预测变化样本 | 5915 | 721 |
| 类别翻转 | 276 | 26 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2152 → 4598 | 284 → 605 |
| 概率变化样本 | 7997 | 1015 |
| 最大概率差的均值 | 0.102402 | 0.102093 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.53% | 72.53% |
| 全量 Macro-F1 | 73.02% | 79.47% |

验证集：修复 481 · 退化 63 · 新增误标 149


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_food_experience | 12994 | 1701 |
| lf_negative_food_experience | 9126 | 1130 |
| lf_positive_value_and_recommendation | 3399 | 520 |
| lf_negative_service_and_value | 5096 | 630 |
| lf_positive_atmosphere_and_convenience | 8068 | 1053 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c4f50c3f337274c08f9a216c936512b1781137f265bc36254e98294533ea0e00 | b8982e6dcac903b7da2446846ef1d2b7ac3da7dc870b09c4b96b5299dd0e4802 |
| results/lf_votes.csv | b595dbdf3539d34cd3a0c833fd1a4036e7b5d19abf2e7be81bc3b0c2b16f091b | 522de28e3a3bf14615aad726bb7d7deecc7a81d71a055d165643f8fd043e2815 |
| simple_vote/weak_labels.csv | b8d9c056a2b6dac3f3dcf6102cf98d90f53a8d9e8108123606611615b58a5560 | 9ef0aaf175e171c830d36db0ca43786fa9503002818361c28131ca3b3294e7e9 |

</details>
