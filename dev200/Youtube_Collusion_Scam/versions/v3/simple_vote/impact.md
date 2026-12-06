# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 200 |
| 投票变化样本 | 231 | 73 |
| LF 覆盖 | 474 → 562 | 88 → 120 |
| LF 新增 / 丢失覆盖 | 88 / 0 | 32 / 0 |
| 聚合输出 | 472 → 557 | 88 → 117 |
| 新增 / 丢失输出 | 86 / 1 | 29 / 0 |
| 预测变化样本 | 87 | 29 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 14 | 0 → 4 |
| 概率变化样本 | 95 | 29 |
| 最大概率差的均值 | 0.036014 | 0.070833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.50% | 56.50% |
| 全量 Macro-F1 | 59.45% | 71.54% |

验证集：修复 26 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_multi_speaker_disagreement_zero | 93 | 32 |
| lf_professional_trader_help_chain | 91 | 29 |
| lf_organic_ticker_debate_zero | 41 | 11 |
| lf_token_contract_hype_chain | 56 | 16 |
| lf_crypto_skepticism_debate_zero | 3 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5c11d9d355f1db2bceca67c071a19409a30918b0930e6178f6da69750d43b692 | 2b117b441349573b2ad2dc777fc835f5d4d700e36c6b9becb7f9d6533d8e8fbd |
| results/lf_votes.csv | 82d8f5a82974e52e2d801b084b8c38d0e7736fa4e4b501819eafdace71410722 | 8e5ee98e0fd9bf59517489ee89a83dd922d8ed5111da1a733c1544847a749aa8 |
| simple_vote/weak_labels.csv | 2a885e413777406741aa6c0b258955466a42a2c452105e293a8384827ab10760 | 174b128d558df0be3f019eb6a19ae5384bdc5c16ec66a196fff2229762c9fc85 |

</details>
