# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 50 |
| 投票变化样本 | 1191 | 17 |
| LF 覆盖 | 3111 → 3480 | 44 → 48 |
| LF 新增 / 丢失覆盖 | 369 / 0 | 4 / 0 |
| 聚合输出 | 3111 → 3480 | 44 → 48 |
| 新增 / 丢失输出 | 369 / 0 | 4 / 0 |
| 预测变化样本 | 369 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 33 → 35 | 0 → 0 |
| 概率变化样本 | 1436 | 26 |
| 最大概率差的均值 | 0.005371 | 0.008211 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 88.00% | 96.00% |
| 全量 Macro-F1 | 96.34% | 98.84% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_dravidian_chat | 124 | 3 |
| lf_ham_emoticon_light | 182 | 4 |
| lf_ham_casual_marker_short | 1012 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 41f4e3edc47fc4e7e91330ec7b97d3a5ef2770c1a4ef68ae22af8f117c08a2d2 | ad1eb78a4d6b0546aff2e6bb8749676acd94933862b8043c1e24a8bf316efbe2 |
| results/lf_votes.csv | 2aaaac795b266c567ac7e107425dd7a2d2ebce179ebfcbc897ca52c6825fec89 | d1fde94ead83afe60d3bd21d12f04ae381c0b1b98ac761ab272511465275904e |
| Snorkel/weak_labels.csv | ab9308deedbfe9255f0457bd1fab8fc978d98bf60c9d897533684afbd5e6da9f | 32de0829f88ccf9c8a6d743a6ce691e4ef5e80f724730ff048e2a4dc7368a213 |

</details>
