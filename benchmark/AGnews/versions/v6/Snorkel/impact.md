# v5 → v6 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 4707 | 753 |
| LF 覆盖 | 50032 → 51238 | 6079 → 6397 |
| LF 新增 / 丢失覆盖 | 1206 / 0 | 318 / 0 |
| 聚合输出 | 50032 → 51238 | 6079 → 6397 |
| 新增 / 丢失输出 | 1206 / 0 | 318 / 0 |
| 预测变化样本 | 1313 | 344 |
| 类别翻转 | 107 | 26 |
| 投票未变但聚合预测变化 | 29 | 4 |
| LF 冲突 | 4150 → 4278 | 405 → 434 |
| 概率变化样本 | 49771 | 6295 |
| 最大概率差的均值 | 0.016194 | 0.023487 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.90% | 47.40% |
| 全量 Macro-F1 | 59.62% | 61.87% |

验证集：修复 306 · 退化 6 · 新增误标 37


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_gaming_console | 689 | 166 |
| lf_sports_scoreline_recap | 232 | 160 |
| lf_sports_league_context | 1531 | 224 |
| lf_business_trade_policy | 287 | 70 |
| lf_business_company_results | 2043 | 160 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 570c36cfca1e87ab6059fb5472e7d79a9a7be736313f101144bcf1bebcd8d2c2 | 9135224db5214ef5108c1946e751db420f2b9e41381a329a1b497b9a92690098 |
| results/lf_votes.csv | a002fd34cffa1d1cf339f76769852576b3a5e9e53c79694e883b3043d89a69b5 | 0228126e82c74973454ceaf43eeb1997cdcf98abba82e3e63cd14359cc1cba75 |
| Snorkel/weak_labels.csv | e0451c1eeaa7ffbcd5c898a73663863e5e257000ac8ff58ccff3bf17a9b56263 | d99f673ffb23097bd45a253e8c6773bca7367c23139449d35e9a51131c2ca52f |

</details>
