# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 50 |
| 投票变化样本 | 14061 | 11 |
| LF 覆盖 | 46285 → 52069 | 37 → 41 |
| LF 新增 / 丢失覆盖 | 5784 / 0 | 4 / 0 |
| 聚合输出 | 44969 → 48384 | 37 → 41 |
| 新增 / 丢失输出 | 5929 / 2514 | 4 / 0 |
| 预测变化样本 | 8443 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2066 → 6228 | 0 → 5 |
| 概率变化样本 | 10293 | 9 |
| 最大概率差的均值 | 0.063909 | 0.091667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.00% | 78.00% |
| 全量 Macro-F1 | 78.63% | 84.71% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_macro_central_bank_lexicon | 11324 | 7 |
| lf_sci_tech_space_aviation_structural | 1693 | 2 |
| lf_sci_tech_biomed_research_lexicon | 1354 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 451b80eb689b7f1e5a22466138bd9477b06837ba4a58163efdf1770a3bffdaa7 | 66ba3597334a8abd99c06fcb354a6e5b8d1ae1b55c78efa01c62681fb6cbc099 |
| results/lf_votes.csv | e16aed8486558578fbb5b3c4b5663c309e09e493df4563e3b5a63e78a3aa6382 | 28ccbf69d62da8448fcc03e95c0baeb37944c0f3c0940b5f73c8ce671d35ce75 |
| simple_vote/weak_labels.csv | e51ec7f1220d430b8002b2bf45d25fe8ee64b2bf4eb741539f28267ee42c85bb | 14c1779c60b85800136015bc9e78e153d412406f7e8aee8e4a53288b4fc4a1f5 |

</details>
