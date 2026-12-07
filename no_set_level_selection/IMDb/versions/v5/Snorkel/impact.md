# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 2801 | 357 |
| LF 覆盖 | 11069 → 11372 | 1349 → 1389 |
| LF 新增 / 丢失覆盖 | 352 / 49 | 49 / 9 |
| 聚合输出 | 11069 → 11372 | 1349 → 1389 |
| 新增 / 丢失输出 | 352 / 49 | 49 / 9 |
| 预测变化样本 | 463 | 70 |
| 类别翻转 | 62 | 12 |
| 投票未变但聚合预测变化 | 22 | 3 |
| LF 冲突 | 608 → 721 | 82 → 99 |
| 概率变化样本 | 5603 | 701 |
| 最大概率差的均值 | 0.011536 | 0.014480 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 47.56% | 49.04% |
| 全量 Macro-F1 | 61.74% | 63.05% |

验证集：修复 46 · 退化 9 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_endorsement_pattern | 233 | 30 |
| lf_neg_expectation_gap_lex | 871 | 131 |
| lf_neg_regret_hostility_pattern | 595 | 88 |
| lf_pos_emotional_praise_lex | 1199 | 126 |
| lf_neg_faint_praise_structural | 24 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a5a7c1c123c7d1d6a782ea142a5412bf5fd4fe23523c79bbf24d70be9424b591 | 2078b1b614c6da7b1ac866df15e80673778057a77c43ee77b28cb1fb8ca8acda |
| results/lf_votes.csv | 3c4f5fa5b3cfd4d7fa48b8d7d85fe082b9f67c14678c0a75f7a6d9c128b13e62 | 7d0d4b167c95ee2a235d285a7bb71ca1ce9bdc11e11519082ae5de70b2350846 |
| Snorkel/weak_labels.csv | d06e3d14bdad0a614e2407d8467a61ed17d0be4db1a9ef051350cd8c3d30217c | 1089fed3c157761bcb6cb907f0ffb35f6b97e580d13f9369e2aab1ab671f7c4f |

</details>
