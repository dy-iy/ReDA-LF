# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 50 |
| 投票变化样本 | 10979 | 9 |
| LF 覆盖 | 52069 → 48311 | 41 → 43 |
| LF 新增 / 丢失覆盖 | 412 / 4170 | 2 / 0 |
| 聚合输出 | 48384 → 46945 | 41 → 43 |
| 新增 / 丢失输出 | 2873 / 4312 | 2 / 0 |
| 预测变化样本 | 7188 | 2 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6228 → 2327 | 5 → 0 |
| 概率变化样本 | 8972 | 7 |
| 最大概率差的均值 | 0.054481 | 0.061667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.00% | 82.00% |
| 全量 Macro-F1 | 84.71% | 87.77% |

验证集：修复 2 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_macro_central_bank_lexicon | 10206 | 7 |
| lf_sci_tech_policy_digital_rights | 348 | 1 |
| lf_sci_historical_archaeology_research | 450 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 66ba3597334a8abd99c06fcb354a6e5b8d1ae1b55c78efa01c62681fb6cbc099 | 82bd97ab243160259cad805227ac2f71dc91ca71ce29bb57f1c43b7a3f39870c |
| results/lf_votes.csv | 28ccbf69d62da8448fcc03e95c0baeb37944c0f3c0940b5f73c8ce671d35ce75 | 3b9b18c660087808e4a10d6b03e3b9ef14cbec513c944342c827e02bfdf4fe21 |
| simple_vote/weak_labels.csv | 14c1779c60b85800136015bc9e78e153d412406f7e8aee8e4a53288b4fc4a1f5 | bfbca9d54e874907010446b3d3a7463ec415d22507b3abf7f89225709a3e9bad |

</details>
