# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1442 | 217 |
| LF 覆盖 | 288 → 1692 | 46 → 259 |
| LF 新增 / 丢失覆盖 | 1404 / 0 | 213 / 0 |
| 聚合输出 | 288 → 1692 | 46 → 259 |
| 新增 / 丢失输出 | 1404 / 0 | 213 / 0 |
| 预测变化样本 | 1441 | 218 |
| 类别翻转 | 37 | 5 |
| 投票未变但聚合预测变化 | 4 | 1 |
| LF 冲突 | 2 → 7 | 0 → 1 |
| 概率变化样本 | 1692 | 259 |
| 最大概率差的均值 | 0.020925 | 0.022452 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 0.80% | 10.00% |
| 全量 Macro-F1 | 1.03% | 12.05% |

验证集：修复 184 · 退化 0 · 新增误标 34


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 1062 | 160 |
| lf_sexist_derogatory_female_terms | 176 | 24 |
| lf_not_sexist_supportive_lexicon | 120 | 15 |
| lf_not_sexist_citation_context | 175 | 34 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0deb9e218e373260ed09df953b67e4b7d594c298cf8e1355a256ebdc81b0142c | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 |
| results/lf_votes.csv | f124034edee5f242c93cf3338d80f1de71b179a050f31cdc974cb2f897fda13f | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 |
| Snorkel/weak_labels.csv | 25d6c1a224c1ed63699982d24d619be75fd453d55d4ab44368ab636985e4cfbc | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 |

</details>
