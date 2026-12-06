# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 200 |
| 投票变化样本 | 354 | 69 |
| LF 覆盖 | 309 → 474 | 62 → 88 |
| LF 新增 / 丢失覆盖 | 165 / 0 | 27 / 1 |
| 聚合输出 | 309 → 474 | 62 → 88 |
| 新增 / 丢失输出 | 165 / 0 | 27 / 1 |
| 预测变化样本 | 167 | 28 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 2 | 0 → 0 |
| 概率变化样本 | 351 | 59 |
| 最大概率差的均值 | 0.056379 | 0.060763 |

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
| Snorkel/metrics.json | 3837202b4187e55074e202a6d54425f90b11db74b2be876421e19dcfec009a10 | 8324ee95f01bc6bfae8b12e45008b00a2ebe7f72defa7055a692e194cbca4010 |
| results/lf_votes.csv | 729bae645b897bff4262d88736986167b25739c77f78c913683f0d7930c71062 | 82d8f5a82974e52e2d801b084b8c38d0e7736fa4e4b501819eafdace71410722 |
| Snorkel/weak_labels.csv | 6cb7ecb6b6d7187ab50877b9793b4f2accca43a5a4788e5baee1232175165e16 | 93765c0a8e3be07bf7f16a0a18aece3332eee74e6c321241774683d6cac4fe25 |

</details>
