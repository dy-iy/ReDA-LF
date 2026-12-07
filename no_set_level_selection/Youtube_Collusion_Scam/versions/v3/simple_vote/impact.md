# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 336 | 110 |
| LF 覆盖 | 512 → 668 | 162 → 212 |
| LF 新增 / 丢失覆盖 | 156 / 0 | 50 / 0 |
| 聚合输出 | 512 → 664 | 161 → 210 |
| 新增 / 丢失输出 | 155 / 3 | 51 / 2 |
| 预测变化样本 | 159 | 53 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 7 | 1 → 2 |
| 概率变化样本 | 161 | 53 |
| 最大概率差的均值 | 0.063761 | 0.086039 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 51.62% | 66.88% |
| 全量 Macro-F1 | 67.01% | 80.05% |

验证集：修复 49 · 退化 2 · 新增误标 2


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
| simple_vote/metrics.json | 42fdf6629b14037a4114530f59fae36832a0c2e90612314daf3cdca1151c043f | b5bb7c787e48c1f2c43fac04df6994bae9b77101003727b39867f09191045c31 |
| results/lf_votes.csv | 7e6caee139e606fb456f97c2637d47db8ebecbaa9c2cf2e3928257877cb70eef | cd509400a6306999eca8ca899da4e42c050bd3361296e0477ca9cac88c1d7286 |
| simple_vote/weak_labels.csv | eb753bcf27e1279a57b98c8a1ef2a1fec5521451b1f7550b99ac9efda8e9f745 | 7877b91d71711df67b9b1082903ac94b24779e90e67f67ec9baa6252cd2a1916 |

</details>
