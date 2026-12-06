# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 200 |
| 投票变化样本 | 231 | 73 |
| LF 覆盖 | 474 → 562 | 88 → 120 |
| LF 新增 / 丢失覆盖 | 88 / 0 | 32 / 0 |
| 聚合输出 | 474 → 562 | 88 → 120 |
| 新增 / 丢失输出 | 88 / 0 | 32 / 0 |
| 预测变化样本 | 89 | 32 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 14 | 0 → 4 |
| 概率变化样本 | 359 | 75 |
| 最大概率差的均值 | 0.030644 | 0.062892 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.50% | 57.50% |
| 全量 Macro-F1 | 59.45% | 71.98% |

验证集：修复 28 · 退化 0 · 新增误标 4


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
| Snorkel/metrics.json | 8324ee95f01bc6bfae8b12e45008b00a2ebe7f72defa7055a692e194cbca4010 | a9801c846a2588b12fc533ea796fdccd88c16f7bd1cdc7dde87c99a5854f360b |
| results/lf_votes.csv | 82d8f5a82974e52e2d801b084b8c38d0e7736fa4e4b501819eafdace71410722 | 8e5ee98e0fd9bf59517489ee89a83dd922d8ed5111da1a733c1544847a749aa8 |
| Snorkel/weak_labels.csv | 93765c0a8e3be07bf7f16a0a18aece3332eee74e6c321241774683d6cac4fe25 | ab5aaf5e0f5f67f85afea12ccc40c66ef6dbc5e8bbf7ee52c71396e35df3c48a |

</details>
