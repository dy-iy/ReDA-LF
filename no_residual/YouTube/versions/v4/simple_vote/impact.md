# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 253 | 21 |
| LF 覆盖 | 833 → 1018 | 77 → 87 |
| LF 新增 / 丢失覆盖 | 185 / 0 | 10 / 0 |
| 聚合输出 | 822 → 1006 | 76 → 86 |
| 新增 / 丢失输出 | 185 / 1 | 10 / 0 |
| 预测变化样本 | 186 | 10 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 33 → 35 | 1 → 1 |
| 概率变化样本 | 187 | 10 |
| 最大概率差的均值 | 0.055358 | 0.041667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.50% | 70.83% |
| 全量 Macro-F1 | 76.46% | 82.64% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_directive_imperative | 229 | 13 |
| lf_nostalgia_age_reflection | 11 | 3 |
| lf_multilingual_promo_terms | 6 | 2 |
| lf_performer_voice_opinion | 7 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4c967a44558488a4ea9b4310d5f0e28125a7eddf952413197b0c521a2d99c4a4 | 88ccb19650ea797a21e0ceb32478fb0a6b88b2aa177a91416c88ca0e95474432 |
| results/lf_votes.csv | dc42d6480a27362c0fe71d66e0ec34d0e7af5fb3f044f0d15f8adbb46d40bafa | 2cb0cbf8d02a50033db1a95d56c78ca90750dd69b8c55b2eef06bfc530dd538a |
| simple_vote/weak_labels.csv | 407fda5282e3435ff86403531ce50dcd9ccf8ffe03128a49e65e1bbe08cf78b9 | 168ebb1f86f04fdae1d858c58971c514f3bf9d5159a59245c05b580cf9b34138 |

</details>
