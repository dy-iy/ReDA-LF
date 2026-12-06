# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 200 |
| 投票变化样本 | 516 | 33 |
| LF 覆盖 | 2723 → 2810 | 128 → 136 |
| LF 新增 / 丢失覆盖 | 87 / 0 | 8 / 0 |
| 聚合输出 | 2677 → 2765 | 127 → 135 |
| 新增 / 丢失输出 | 88 / 0 | 8 / 0 |
| 预测变化样本 | 88 | 8 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 46 | 1 → 1 |
| 概率变化样本 | 88 | 8 |
| 最大概率差的均值 | 0.009553 | 0.020000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.50% | 67.50% |
| 全量 Macro-F1 | 84.35% | 86.10% |

验证集：修复 8 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_html_entity_placeholder | 212 | 12 |
| lf_ham_slang_shorthand_net | 224 | 12 |
| lf_ham_apology_relationship | 121 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3e60ec393312e1dd48c638951186eb271b4a02e60329f275d83bdce9ac927bc3 | b34faa7f5c5f955f9d2b90d7e08736a55ffb53b561416b1cf4d2abccfbc249cd |
| results/lf_votes.csv | b66dc2489dd0974a2cb80c581cff38da1324c7caecc8a7a3a969c00144aa323f | c21b16a19685f4547f0ee018447722b4005d73804300a407cc0309792326e5f8 |
| simple_vote/weak_labels.csv | 77cb43d571e47fb8ef9f263ff8fcd86edef6ef75558d2cd35685c71fab8c464f | f1064b11d20ea497c1b61390ecefdbd91363df7a94ff37ceb31dda255d5f39c6 |

</details>
