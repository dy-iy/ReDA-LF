# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1000 | 147 |
| LF 覆盖 | 288 → 1245 | 46 → 190 |
| LF 新增 / 丢失覆盖 | 957 / 0 | 144 / 0 |
| 聚合输出 | 288 → 1245 | 46 → 190 |
| 新增 / 丢失输出 | 957 / 0 | 144 / 0 |
| 预测变化样本 | 972 | 144 |
| 类别翻转 | 15 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 10 | 0 → 0 |
| 概率变化样本 | 1245 | 190 |
| 最大概率差的均值 | 0.012359 | 0.012579 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 0.80% | 7.10% |
| 全量 Macro-F1 | 1.03% | 8.33% |

验证集：修复 126 · 退化 0 · 新增误标 18


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_general_profanity | 823 | 117 |
| lf_sexist_sexual_objectification | 124 | 24 |
| lf_sexist_women_generalization | 35 | 4 |
| lf_not_sexist_meta_rebuttal | 21 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0deb9e218e373260ed09df953b67e4b7d594c298cf8e1355a256ebdc81b0142c | 519d1745ca7e8091d8f4ce146287b9dbc6b522d5cefc0ca1008f7fea96b3b335 |
| results/lf_votes.csv | f124034edee5f242c93cf3338d80f1de71b179a050f31cdc974cb2f897fda13f | 9d7ca71377ad32b00e226776be179f7430cf5e701ecf564cf5b3de6988a5f203 |
| Snorkel/weak_labels.csv | 25d6c1a224c1ed63699982d24d619be75fd453d55d4ab44368ab636985e4cfbc | dbf4d8e2ee996346d69647618d69f2d2c7cb2398ce1dbf0f193769885ccbfef1 |

</details>
