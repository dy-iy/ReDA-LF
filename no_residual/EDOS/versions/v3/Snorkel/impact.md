# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 986 | 154 |
| LF 覆盖 | 1245 → 1565 | 190 → 238 |
| LF 新增 / 丢失覆盖 | 359 / 39 | 55 / 7 |
| 聚合输出 | 1245 → 1565 | 190 → 238 |
| 新增 / 丢失输出 | 359 / 39 | 55 / 7 |
| 预测变化样本 | 421 | 69 |
| 类别翻转 | 23 | 7 |
| 投票未变但聚合预测变化 | 8 | 1 |
| LF 冲突 | 10 → 13 | 0 → 0 |
| 概率变化样本 | 1604 | 245 |
| 最大概率差的均值 | 0.011020 | 0.011374 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 7.10% | 8.50% |
| 全量 Macro-F1 | 8.33% | 10.91% |

验证集：修复 31 · 退化 3 · 新增误标 31


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_general_profanity | 58 | 11 |
| lf_sexist_female_negative_lexicon | 172 | 24 |
| lf_sexist_universal_generalization | 71 | 14 |
| lf_sexist_commodification | 21 | 7 |
| lf_not_sexist_profanity_no_female | 690 | 103 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 519d1745ca7e8091d8f4ce146287b9dbc6b522d5cefc0ca1008f7fea96b3b335 | 3681a4dd5c271dca2c84ec36c83e61d300f6b09f1e0e107f3a0ce0d098f16e9e |
| results/lf_votes.csv | 9d7ca71377ad32b00e226776be179f7430cf5e701ecf564cf5b3de6988a5f203 | aaffc72de0eae9670741b37d031933000e77b8ffa7820e767cded6566343290d |
| Snorkel/weak_labels.csv | dbf4d8e2ee996346d69647618d69f2d2c7cb2398ce1dbf0f193769885ccbfef1 | 8b3151132621ab6e851d70c350204e895499d2b095fed22a79c88ae7a8e7aa08 |

</details>
