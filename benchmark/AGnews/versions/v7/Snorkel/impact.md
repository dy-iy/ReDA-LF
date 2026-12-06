# v6 → v7 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 11375 | 1463 |
| LF 覆盖 | 51238 → 54305 | 6397 → 6827 |
| LF 新增 / 丢失覆盖 | 3067 / 0 | 430 / 0 |
| 聚合输出 | 51238 → 54305 | 6397 → 6827 |
| 新增 / 丢失输出 | 3067 / 0 | 430 / 0 |
| 预测变化样本 | 3418 | 467 |
| 类别翻转 | 351 | 37 |
| 投票未变但聚合预测变化 | 94 | 2 |
| LF 冲突 | 4278 → 4517 | 434 → 463 |
| 概率变化样本 | 52630 | 6722 |
| 最大概率差的均值 | 0.047681 | 0.050128 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 47.40% | 50.78% |
| 全量 Macro-F1 | 61.87% | 64.64% |

验证集：修复 426 · 退化 20 · 新增误标 36


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_match_context | 5076 | 798 |
| lf_world_lethal_conflict_report | 2068 | 177 |
| lf_business_financial_metrics | 3218 | 330 |
| lf_business_labor_consumer_macro | 978 | 156 |
| lf_world_diplomatic_junta | 156 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9135224db5214ef5108c1946e751db420f2b9e41381a329a1b497b9a92690098 | ae3c62746c3bcc03d8da326cd21516c9496e97cfe96dfa268bfebe058230b4be |
| results/lf_votes.csv | 0228126e82c74973454ceaf43eeb1997cdcf98abba82e3e63cd14359cc1cba75 | 725f82deffb078a55f75502f4c4742b6c8b9bb6078ffff5e2db7b7d31c4ed9f0 |
| Snorkel/weak_labels.csv | d99f673ffb23097bd45a253e8c6773bca7367c23139449d35e9a51131c2ca52f | 85ca590e9e74b901ee94289826433a5a00fa0a69c389b254eda9eb44a68a7e98 |

</details>
