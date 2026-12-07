# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 7421 | 984 |
| LF 覆盖 | 16985 → 18193 | 2233 → 2383 |
| LF 新增 / 丢失覆盖 | 1208 / 0 | 150 / 0 |
| 聚合输出 | 16985 → 18193 | 2233 → 2383 |
| 新增 / 丢失输出 | 1208 / 0 | 150 / 0 |
| 预测变化样本 | 1408 | 174 |
| 类别翻转 | 200 | 24 |
| 投票未变但聚合预测变化 | 19 | 2 |
| LF 冲突 | 1028 → 1249 | 110 → 139 |
| 概率变化样本 | 11092 | 1354 |
| 最大概率差的均值 | 0.029514 | 0.028931 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 52.76% | 55.82% |
| 全量 Macro-F1 | 65.73% | 67.68% |

验证集：修复 133 · 退化 17 · 新增误标 41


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
| Snorkel/metrics.json | a17b5435b5b27d65fe324666d194eb2d76a639c349f8c92fa88f5a126cc6bce8 | aa605c2a658e4ac8dfafaebee922b797ebb366c2ee072ebfb6b921154a4141be |
| results/lf_votes.csv | 7137c56bde8567a390cdd6aa8585c6d9194fe347c1089b41a128defd5d8af1c6 | 9f93bf0305892c044f6973854f7a709ab0d08964b7926c8bdb1f6a8edbbeeb2f |
| Snorkel/weak_labels.csv | f10209661a47fb2063a0a42729735d0ab179d7d29a6a7446bce6b63d372457b1 | 7f370fae65d596d3fd8074fada33bd0822b3b8e9c9340c8df51714e1aeb8f749 |

</details>
