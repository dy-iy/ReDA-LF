# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 253 | 21 |
| LF 覆盖 | 833 → 1018 | 77 → 87 |
| LF 新增 / 丢失覆盖 | 185 / 0 | 10 / 0 |
| 聚合输出 | 833 → 1018 | 77 → 87 |
| 新增 / 丢失输出 | 185 / 0 | 10 / 0 |
| 预测变化样本 | 185 | 10 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 33 → 35 | 1 → 1 |
| 概率变化样本 | 670 | 48 |
| 最大概率差的均值 | 0.030962 | 0.029401 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.83% | 67.50% |
| 全量 Macro-F1 | 74.10% | 78.33% |

验证集：修复 8 · 退化 0 · 新增误标 2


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
| Snorkel/metrics.json | 005028235a4620f44a454ae53e38847689c7286097e1943a07c120b1d9812393 | 9f25f6b9de92ba1d48ce9fdc2a3f48742069615c88bfb6041810a6fb7202c6ba |
| results/lf_votes.csv | dc42d6480a27362c0fe71d66e0ec34d0e7af5fb3f044f0d15f8adbb46d40bafa | 2cb0cbf8d02a50033db1a95d56c78ca90750dd69b8c55b2eef06bfc530dd538a |
| Snorkel/weak_labels.csv | b4047d65cf7f56ee7470516905da69c8adeac5c9ed7ab037c6ff07ded21fa978 | 6e7b26c597ea1bee0599c9b15af379a6d1e6074a082a3d9f5089fea8d4de0e20 |

</details>
