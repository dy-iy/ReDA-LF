# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 387 | 112 |
| LF 覆盖 | 843 → 962 | 237 → 262 |
| LF 新增 / 丢失覆盖 | 126 / 7 | 26 / 1 |
| 聚合输出 | 843 → 954 | 237 → 262 |
| 新增 / 丢失输出 | 126 / 15 | 26 / 1 |
| 预测变化样本 | 142 | 27 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 8 | 0 → 0 |
| 概率变化样本 | 142 | 27 |
| 最大概率差的均值 | 0.056927 | 0.043831 |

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
| simple_vote/metrics.json | 778821634a33df2118a45d04f2a3eceeef2e7f3c72926729bebe5c189113cf2b | d16c92d2778f1bb5b3c092982e544c714f496c343776f481e727cf6b96326f94 |
| results/lf_votes.csv | 30f397556a968ad22a42056efb6d5ef9ad3f94d873458da557f512e35709f5bf | 78804240117ac6ed5ef10fd0af0e78d391f8deeaf4897968ce143a6ede3980d7 |
| simple_vote/weak_labels.csv | 1a280becd32d24f9f1def2b0073194cd291b5e609dcaa0c32329efee5b3cb56d | 05a1860a7f6ba5a0391ca6395e0cafa82e98ef18e05742020deaf18d23471f70 |

</details>
