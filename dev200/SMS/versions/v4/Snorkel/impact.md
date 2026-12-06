# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 200 |
| 投票变化样本 | 516 | 33 |
| LF 覆盖 | 2723 → 2810 | 128 → 136 |
| LF 新增 / 丢失覆盖 | 87 / 0 | 8 / 0 |
| 聚合输出 | 2723 → 2810 | 128 → 136 |
| 新增 / 丢失输出 | 87 / 0 | 8 / 0 |
| 预测变化样本 | 87 | 8 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 46 | 1 → 1 |
| 概率变化样本 | 1088 | 66 |
| 最大概率差的均值 | 0.003383 | 0.006207 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.50% | 67.50% |
| 全量 Macro-F1 | 84.21% | 85.96% |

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
| Snorkel/metrics.json | 6c1b9dede82a828c9cab9dbf206275eb2e431aef3bdcd5f68f319fc2ab119610 | d6d5da43b6ebd7a9d458003f0a9696956d62cb515ebb38895ae6d05f97221744 |
| results/lf_votes.csv | b66dc2489dd0974a2cb80c581cff38da1324c7caecc8a7a3a969c00144aa323f | c21b16a19685f4547f0ee018447722b4005d73804300a407cc0309792326e5f8 |
| Snorkel/weak_labels.csv | b1e2bb204a061308c8ec51ad234d229838b8c1f2c997d063f280045415bc58c9 | 246b9506de58d14ad15328ff5225b80334ec30e76a1f1a3f771d1622b9f306ff |

</details>
