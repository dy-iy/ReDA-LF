# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 200 |
| 投票变化样本 | 354 | 69 |
| LF 覆盖 | 309 → 474 | 62 → 88 |
| LF 新增 / 丢失覆盖 | 165 / 0 | 27 / 1 |
| 聚合输出 | 309 → 472 | 62 → 88 |
| 新增 / 丢失输出 | 165 / 2 | 27 / 1 |
| 预测变化样本 | 167 | 28 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 2 | 0 → 0 |
| 概率变化样本 | 167 | 28 |
| 最大概率差的均值 | 0.066481 | 0.070000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 43.50% |
| 全量 Macro-F1 | 44.82% | 59.45% |

验证集：修复 27 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_guided_profit_referral_chain | 202 | 43 |
| lf_impersonation_warning_zero | 82 | 10 |
| lf_skeptic_to_profit_reinvest_chain | 139 | 29 |
| lf_technical_market_debate_zero | 16 | 7 |
| lf_independent_risk_discussion | 0 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 680cbbc6b7356ba36b71e266fda7ee78ff5c1d58eb948eb2e924a4eb01263590 | 5c11d9d355f1db2bceca67c071a19409a30918b0930e6178f6da69750d43b692 |
| results/lf_votes.csv | 729bae645b897bff4262d88736986167b25739c77f78c913683f0d7930c71062 | 82d8f5a82974e52e2d801b084b8c38d0e7736fa4e4b501819eafdace71410722 |
| simple_vote/weak_labels.csv | 0fb01d4ee4e29ed34c44cae130af4bf9be1b54ff5505a76374e7111171e09350 | 2a885e413777406741aa6c0b258955466a42a2c452105e293a8384827ab10760 |

</details>
