# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 7421 | 984 |
| LF 覆盖 | 16985 → 18193 | 2233 → 2383 |
| LF 新增 / 丢失覆盖 | 1208 / 0 | 150 / 0 |
| 聚合输出 | 16434 → 17636 | 2169 → 2321 |
| 新增 / 丢失输出 | 1354 / 152 | 172 / 20 |
| 预测变化样本 | 1515 | 194 |
| 类别翻转 | 9 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1028 → 1249 | 110 → 139 |
| 概率变化样本 | 1772 | 217 |
| 最大概率差的均值 | 0.024328 | 0.024173 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 52.58% | 55.97% |
| 全量 Macro-F1 | 66.34% | 68.73% |

验证集：修复 141 · 退化 12 · 新增误标 33


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_affective_warmth_balance | 3821 | 531 |
| lf_neg_expectation_letdown_balance | 1461 | 186 |
| lf_pos_exclaim_superlative_structure | 2839 | 398 |
| lf_neg_price_value_gripe_balance | 438 | 46 |
| lf_neg_long_question_complaint | 255 | 32 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 573795329fe45024a05439bf306a5425926d40e44d86cc2fb3910b59e17d7e2a | 240ab30833871bb2b209eeeff5bd9636a2a017f5f5fabd262313a2c54db9a279 |
| results/lf_votes.csv | 7137c56bde8567a390cdd6aa8585c6d9194fe347c1089b41a128defd5d8af1c6 | 9f93bf0305892c044f6973854f7a709ab0d08964b7926c8bdb1f6a8edbbeeb2f |
| simple_vote/weak_labels.csv | 1ae61f7e307565408b8d141fdfc84d4be97141175f9115bc1a523f1e1613bcf4 | 4c632fa3b284cac4da9dbfda9d10552c667dfc681d99a9a0a5c61dd44e005100 |

</details>
