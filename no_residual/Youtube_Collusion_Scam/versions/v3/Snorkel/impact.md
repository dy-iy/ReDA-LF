# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 387 | 112 |
| LF 覆盖 | 843 → 962 | 237 → 262 |
| LF 新增 / 丢失覆盖 | 126 / 7 | 26 / 1 |
| 聚合输出 | 843 → 962 | 237 → 262 |
| 新增 / 丢失输出 | 126 / 7 | 26 / 1 |
| 预测变化样本 | 142 | 27 |
| 类别翻转 | 9 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 8 | 0 → 0 |
| 概率变化样本 | 839 | 218 |
| 最大概率差的均值 | 0.086670 | 0.072765 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 74.35% | 82.79% |
| 全量 Macro-F1 | 82.23% | 89.20% |

验证集：修复 26 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 47 | 14 |
| lf_lex_profit_praise_vs_skeptic | 292 | 93 |
| lf_multi_speaker_profit_claims | 191 | 45 |
| lf_lex_devotion_vs_warning | 65 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d39424e4582e5737d77562f2b623db0aa46d872366235e0f3d5625ce6a14a30a | 4370cb5a5b5419170750007cbeb01025092e956ee40d86b0d08bd711ddd725cf |
| results/lf_votes.csv | 30f397556a968ad22a42056efb6d5ef9ad3f94d873458da557f512e35709f5bf | 78804240117ac6ed5ef10fd0af0e78d391f8deeaf4897968ce143a6ede3980d7 |
| Snorkel/weak_labels.csv | 954870af544834e7adfff9ddf9b35801f96513fa17c42c5991d18805b3d19a94 | d22b773b6b2189c0c4a484f7e1d9299c31c4886023f41430f56b1942254e71d5 |

</details>
