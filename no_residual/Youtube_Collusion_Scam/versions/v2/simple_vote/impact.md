# v1 → v2 · simple_vote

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
| 概率变化样本 | 534 | 143 |
| 最大概率差的均值 | 0.212580 | 0.232143 |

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
| simple_vote/metrics.json | 6cfe0e5291a034d6c9b9e01f01c58c92c1967791c1a8b4c319ad84542e6b5e8c | 778821634a33df2118a45d04f2a3eceeef2e7f3c72926729bebe5c189113cf2b |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | 30f397556a968ad22a42056efb6d5ef9ad3f94d873458da557f512e35709f5bf |
| simple_vote/weak_labels.csv | f8f5a5e79a36bb3d6ed62f87cf1f6ba81182554f04c0e5af7d617ac8632d7b6f | 1a280becd32d24f9f1def2b0073194cd291b5e609dcaa0c32329efee5b3cb56d |

</details>
