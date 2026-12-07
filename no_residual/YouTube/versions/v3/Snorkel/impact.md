# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 343 | 40 |
| LF 覆盖 | 797 → 833 | 73 → 77 |
| LF 新增 / 丢失覆盖 | 48 / 12 | 4 / 0 |
| 聚合输出 | 797 → 833 | 73 → 77 |
| 新增 / 丢失输出 | 48 / 12 | 4 / 0 |
| 预测变化样本 | 166 | 6 |
| 类别翻转 | 106 | 2 |
| 投票未变但聚合预测变化 | 66 | 1 |
| LF 冲突 | 46 → 33 | 2 → 1 |
| 概率变化样本 | 845 | 77 |
| 最大概率差的均值 | 0.104217 | 0.102383 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.00% | 60.83% |
| 全量 Macro-F1 | 74.68% | 74.10% |

验证集：修复 3 · 退化 2 · 新增误标 3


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
| Snorkel/metrics.json | fccc7cfd9796af31f062f8c18fa58f93015b2f54b6dc72d4093d92a67680f63c | 005028235a4620f44a454ae53e38847689c7286097e1943a07c120b1d9812393 |
| results/lf_votes.csv | a322a9edf55d59e480e4c40ba4dc4fb2df4724d7fb72bfce2aa8988714886a0e | dc42d6480a27362c0fe71d66e0ec34d0e7af5fb3f044f0d15f8adbb46d40bafa |
| Snorkel/weak_labels.csv | 5d90e860ae65f7d596202158da06f81af12afd989eb9795ca14c2c0c592ba094 | b4047d65cf7f56ee7470516905da69c8adeac5c9ed7ab037c6ff07ded21fa978 |

</details>
