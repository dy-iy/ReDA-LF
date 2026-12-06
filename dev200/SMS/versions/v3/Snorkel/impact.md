# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 200 |
| 投票变化样本 | 670 | 40 |
| LF 覆盖 | 2477 → 2723 | 110 → 128 |
| LF 新增 / 丢失覆盖 | 246 / 0 | 18 / 0 |
| 聚合输出 | 2477 → 2723 | 110 → 128 |
| 新增 / 丢失输出 | 246 / 0 | 18 / 0 |
| 预测变化样本 | 247 | 18 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 41 → 46 | 1 → 1 |
| 概率变化样本 | 2722 | 128 |
| 最大概率差的均值 | 0.030194 | 0.051037 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 54.50% | 63.50% |
| 全量 Macro-F1 | 76.18% | 84.21% |

验证集：修复 18 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_ringtone_gadget_offer | 212 | 16 |
| lf_ham_short_ack_casual | 233 | 10 |
| lf_ham_everyday_logistics | 179 | 12 |
| lf_ham_contact_number_request | 56 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 36944435a125c5cf5badac919a5474b50fc2cc279c2a730984409419b3c635bf | 6c1b9dede82a828c9cab9dbf206275eb2e431aef3bdcd5f68f319fc2ab119610 |
| results/lf_votes.csv | 0baa3a20e0e8b77a7d3fd52f636f643174749a36a21ef7e3ef9d649e16023762 | b66dc2489dd0974a2cb80c581cff38da1324c7caecc8a7a3a969c00144aa323f |
| Snorkel/weak_labels.csv | af56a3a0dd4be4ae557289905df97ece74876176216f560a0cbcd1fb0faeb908 | b1e2bb204a061308c8ec51ad234d229838b8c1f2c997d063f280045415bc58c9 |

</details>
