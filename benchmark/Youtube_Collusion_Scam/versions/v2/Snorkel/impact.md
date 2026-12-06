# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 469 | 164 |
| LF 覆盖 | 309 → 556 | 96 → 183 |
| LF 新增 / 丢失覆盖 | 247 / 0 | 87 / 0 |
| 聚合输出 | 309 → 556 | 96 → 183 |
| 新增 / 丢失输出 | 247 / 0 | 87 / 0 |
| 预测变化样本 | 247 | 88 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 3 | 0 → 2 |
| 概率变化样本 | 433 | 139 |
| 最大概率差的均值 | 0.079059 | 0.108385 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.52% | 58.12% |
| 全量 Macro-F1 | 45.17% | 73.46% |

验证集：修复 85 · 退化 0 · 新增误标 3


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
| Snorkel/metrics.json | 3cf5a9c1909d2f8720dcd5a3bda7bf0794058fe3734d3d736708a980b6d1188f | 94837647a54c9d1d72d8ca4734996105ce45add69688c0a383b80cb4243211be |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe |
| Snorkel/weak_labels.csv | afc7731ff5cebfd707e20b05aab03834a1916ded867c8674d879e43072b4d5bd | 7aadaaf38dd0ef81f241d822b03083fce9705660e407f8ba6031d3db3435ebf2 |

</details>
