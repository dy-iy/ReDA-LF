# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 112 | 16 |
| LF 覆盖 | 815 → 808 | 68 → 73 |
| LF 新增 / 丢失覆盖 | 19 / 26 | 7 / 2 |
| 聚合输出 | 815 → 808 | 68 → 73 |
| 新增 / 丢失输出 | 19 / 26 | 7 / 2 |
| 预测变化样本 | 48 | 12 |
| 类别翻转 | 3 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 9 | 3 → 0 |
| 概率变化样本 | 672 | 57 |
| 最大概率差的均值 | 0.021591 | 0.049517 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 52.50% | 60.00% |
| 全量 Macro-F1 | 66.34% | 74.42% |

验证集：修复 10 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 10 | 3 |
| lf_ham_affection_balance | 39 | 6 |
| lf_long_solicitation_pitch | 66 | 6 |
| lf_age_nostalgia_years | 11 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 34deff14405a3c3bb3646b2b1753fa2dc300d057e4d2a016810ee58d833018c3 | 6a4666879f3a3a9a53957df111ab96bc61c7bb9a0047edfbf60f87327ace29c1 |
| results/lf_votes.csv | 1ca77c989a8192faf38baf83f3a41f8e44dc4f249f951ac81e5f4a8ed8846b01 | ee10d2e4782fd5ac2b2d20341063a7eb2caab771bdf4173bf5d23932fe7493d0 |
| Snorkel/weak_labels.csv | 971b6b857472755c6d947ce5acb074739cd275dd9ba4fb25e1826d907c153841 | 574efbbe8739ec7deb8e4eac5ecfdd0fb243cc0da5e83e20aa45d6f973bddea4 |

</details>
