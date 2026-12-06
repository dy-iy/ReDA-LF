# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1442 | 217 |
| LF 覆盖 | 288 → 1692 | 46 → 259 |
| LF 新增 / 丢失覆盖 | 1404 / 0 | 213 / 0 |
| 聚合输出 | 286 → 1685 | 46 → 258 |
| 新增 / 丢失输出 | 1402 / 3 | 212 / 0 |
| 预测变化样本 | 1405 | 212 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 7 | 0 → 1 |
| 概率变化样本 | 1405 | 212 |
| 最大概率差的均值 | 0.050179 | 0.053000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.25% | 12.05% |
| 全量 Macro-F1 | 6.68% | 20.05% |

验证集：修复 196 · 退化 0 · 新增误标 16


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
| simple_vote/metrics.json | 4477468300470c42980c3a0d0523b3b4a2177f0f1bed80526177b275254d9bc0 | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 |
| results/lf_votes.csv | f124034edee5f242c93cf3338d80f1de71b179a050f31cdc974cb2f897fda13f | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 |
| simple_vote/weak_labels.csv | 0f88a3c0d29cba0b374f334fd054b896f1ebdb1345a0b808a3d5cf04463da48a | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda |

</details>
