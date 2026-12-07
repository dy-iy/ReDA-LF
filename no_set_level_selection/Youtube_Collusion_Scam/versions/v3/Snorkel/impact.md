# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 336 | 110 |
| LF 覆盖 | 512 → 668 | 162 → 212 |
| LF 新增 / 丢失覆盖 | 156 / 0 | 50 / 0 |
| 聚合输出 | 512 → 668 | 162 → 212 |
| 新增 / 丢失输出 | 156 / 0 | 50 / 0 |
| 预测变化样本 | 156 | 50 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 7 | 1 → 2 |
| 概率变化样本 | 450 | 142 |
| 最大概率差的均值 | 0.057341 | 0.077371 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 51.95% | 67.53% |
| 全量 Macro-F1 | 67.24% | 80.49% |

验证集：修复 48 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_organic_crypto_valuation_debate | 164 | 59 |
| lf_prediction_mockery_organic | 91 | 30 |
| lf_market_cycle_realism_debate | 43 | 24 |
| lf_third_party_benefit_echo | 134 | 38 |
| lf_independent_risk_discussion | 0 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 23f0dcecd690b957f59200e40af8f38800a92c42a57f807242d7f2f1b0c8b983 | 657a58fdaeef90dcb85efb63992a16541f4f0f5d6b24abd8f99b53372212ff91 |
| results/lf_votes.csv | 7e6caee139e606fb456f97c2637d47db8ebecbaa9c2cf2e3928257877cb70eef | cd509400a6306999eca8ca899da4e42c050bd3361296e0477ca9cac88c1d7286 |
| Snorkel/weak_labels.csv | 8305a4d5d0482a72440ee054d4f5786c6a1dd38883870a15f4fb22b356988aae | 056bfc95b0e38661779a84f0e72c3074cb77e6a71c31fd803da819f5afb4f329 |

</details>
