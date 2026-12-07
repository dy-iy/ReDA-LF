# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 617 | 166 |
| LF 覆盖 | 309 → 843 | 96 → 237 |
| LF 新增 / 丢失覆盖 | 534 / 0 | 142 / 1 |
| 聚合输出 | 309 → 843 | 96 → 237 |
| 新增 / 丢失输出 | 534 / 0 | 142 / 1 |
| 预测变化样本 | 534 | 143 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 0 | 0 → 0 |
| 概率变化样本 | 720 | 194 |
| 最大概率差的均值 | 0.111870 | 0.123587 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.52% | 74.35% |
| 全量 Macro-F1 | 45.17% | 82.23% |

验证集：修复 135 · 退化 0 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_independent_risk_discussion | 1 | 1 |
| lf_short_benign_conversation | 438 | 103 |
| lf_impersonation_warning_thread | 85 | 26 |
| lf_lex_banter_vs_pitch | 173 | 55 |
| lf_gratitude_chain_multispeaker | 17 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3cf5a9c1909d2f8720dcd5a3bda7bf0794058fe3734d3d736708a980b6d1188f | d39424e4582e5737d77562f2b623db0aa46d872366235e0f3d5625ce6a14a30a |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | 30f397556a968ad22a42056efb6d5ef9ad3f94d873458da557f512e35709f5bf |
| Snorkel/weak_labels.csv | afc7731ff5cebfd707e20b05aab03834a1916ded867c8674d879e43072b4d5bd | 954870af544834e7adfff9ddf9b35801f96513fa17c42c5991d18805b3d19a94 |

</details>
