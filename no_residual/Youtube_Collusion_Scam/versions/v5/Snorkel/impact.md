# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 278 | 87 |
| LF 覆盖 | 1009 → 1018 | 274 → 277 |
| LF 新增 / 丢失覆盖 | 9 / 0 | 3 / 0 |
| 聚合输出 | 1009 → 1018 | 274 → 277 |
| 新增 / 丢失输出 | 9 / 0 | 3 / 0 |
| 预测变化样本 | 12 | 4 |
| 类别翻转 | 3 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 24 → 26 | 3 → 1 |
| 概率变化样本 | 689 | 177 |
| 最大概率差的均值 | 0.006707 | 0.008852 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 86.69% | 87.99% |
| 全量 Macro-F1 | 91.49% | 92.51% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lex_skeptic_majority_thread | 2 | 3 |
| lf_multiple_seekers_same_mentor | 235 | 77 |
| lf_mrs_named_mentor_thread | 119 | 36 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | eafdbfcb05a8e277078604f599c5d3cb51b9a2569342e30dd522aef6bbd12cca | bd02e47aa4b786611c8a6e4c40ac7abc8a496e66daf8fe8b5aecc5e5c106989b |
| results/lf_votes.csv | c856ac2b7c18defc3e718bec432d2d0e9c749f49aead7ec41e2d9a1cba75e0ca | 0effadfad87828473b1b1294bf4f9b1dfe43da3f7cf987cce35360ec09db2b12 |
| Snorkel/weak_labels.csv | 9149ea669ea32085917967d3d37df6a6f88a00fde5e9a72f937314afd38aea6c | 233845d85d1682679be4a042400de14d718783318b632681f31e239446ee2f5b |

</details>
