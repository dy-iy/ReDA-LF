# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1141 | 158 |
| LF 覆盖 | 1565 → 2397 | 238 → 354 |
| LF 新增 / 丢失覆盖 | 901 / 69 | 125 / 9 |
| 聚合输出 | 1565 → 2397 | 238 → 354 |
| 新增 / 丢失输出 | 901 / 69 | 125 / 9 |
| 预测变化样本 | 1152 | 161 |
| 类别翻转 | 182 | 27 |
| 投票未变但聚合预测变化 | 68 | 12 |
| LF 冲突 | 13 → 25 | 0 → 4 |
| 概率变化样本 | 1510 | 227 |
| 最大概率差的均值 | 0.013393 | 0.012525 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 8.50% | 12.55% |
| 全量 Macro-F1 | 10.91% | 18.36% |

验证集：修复 87 · 退化 6 · 新增误标 65


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_female_negative_lexicon | 737 | 92 |
| lf_not_sexist_profanity_no_female | 28 | 4 |
| lf_new_neutral_report_or_quote | 353 | 64 |
| lf_new_women_are_negative_predicate | 59 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3681a4dd5c271dca2c84ec36c83e61d300f6b09f1e0e107f3a0ce0d098f16e9e | 2b9e32477dd0ab73d4e5c83d536984d1cb8d1ecb7719b5f67fb68d7346afc34b |
| results/lf_votes.csv | aaffc72de0eae9670741b37d031933000e77b8ffa7820e767cded6566343290d | 356b911ddbb9c2461ec0e887a864add6289ecd28de0b53b0026c483268072b8a |
| Snorkel/weak_labels.csv | 8b3151132621ab6e851d70c350204e895499d2b095fed22a79c88ae7a8e7aa08 | a004e46fdd948ba5d6fd3805c641877e6b3701e9076b69894116c82bc71f6e51 |

</details>
