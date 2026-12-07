# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 343 | 40 |
| LF 覆盖 | 797 → 833 | 73 → 77 |
| LF 新增 / 丢失覆盖 | 48 / 12 | 4 / 0 |
| 聚合输出 | 764 → 822 | 71 → 76 |
| 新增 / 丢失输出 | 74 / 16 | 5 / 0 |
| 预测变化样本 | 93 | 5 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 33 | 2 → 1 |
| 概率变化样本 | 99 | 5 |
| 最大概率差的均值 | 0.026690 | 0.020833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.17% | 62.50% |
| 全量 Macro-F1 | 74.41% | 76.46% |

验证集：修复 4 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 5 | 1 |
| lf_engagement_bait_cta | 32 | 1 |
| lf_short_emotional_no_promo | 323 | 39 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d512003070eef1d5e9b474e6085c3fa033d18dd7ef08e7771d6b785b95f7ffe8 | 4c967a44558488a4ea9b4310d5f0e28125a7eddf952413197b0c521a2d99c4a4 |
| results/lf_votes.csv | a322a9edf55d59e480e4c40ba4dc4fb2df4724d7fb72bfce2aa8988714886a0e | dc42d6480a27362c0fe71d66e0ec34d0e7af5fb3f044f0d15f8adbb46d40bafa |
| simple_vote/weak_labels.csv | c3d8da6843ac93ce8367839f09a7738b1a1af6181a7ce4ef2397cbd794f2f6dc | 407fda5282e3435ff86403531ce50dcd9ccf8ffe03128a49e65e1bbe08cf78b9 |

</details>
