# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 469 | 164 |
| LF 覆盖 | 309 → 556 | 96 → 183 |
| LF 新增 / 丢失覆盖 | 247 / 0 | 87 / 0 |
| 聚合输出 | 309 → 554 | 96 → 182 |
| 新增 / 丢失输出 | 245 / 0 | 87 / 1 |
| 预测变化样本 | 245 | 88 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 3 | 0 → 2 |
| 概率变化样本 | 246 | 89 |
| 最大概率差的均值 | 0.097691 | 0.143939 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.52% | 57.79% |
| 全量 Macro-F1 | 45.17% | 73.21% |

验证集：修复 84 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 142 | 55 |
| lf_capital_profit_testimony | 235 | 71 |
| lf_scam_alert_guardrail | 83 | 26 |
| lf_creator_critique_thread | 4 | 6 |
| lf_devotion_endorsement_chain | 40 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6cfe0e5291a034d6c9b9e01f01c58c92c1967791c1a8b4c319ad84542e6b5e8c | ae8a17db1df36bdc12125e0ff8cc8b4e9ca0fb056778567afdfe97bc1c71d23d |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe |
| simple_vote/weak_labels.csv | f8f5a5e79a36bb3d6ed62f87cf1f6ba81182554f04c0e5af7d617ac8632d7b6f | 354feaf9a3055f002995f5f57c1f596773e29c5b6be7f522fbd76f04be760e7f |

</details>
