# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 200 |
| 投票变化样本 | 670 | 40 |
| LF 覆盖 | 2477 → 2723 | 110 → 128 |
| LF 新增 / 丢失覆盖 | 246 / 0 | 18 / 0 |
| 聚合输出 | 2436 → 2677 | 109 → 127 |
| 新增 / 丢失输出 | 246 / 5 | 18 / 0 |
| 预测变化样本 | 251 | 18 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 41 → 46 | 1 → 1 |
| 概率变化样本 | 251 | 18 |
| 最大概率差的均值 | 0.027456 | 0.045000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 54.50% | 63.50% |
| 全量 Macro-F1 | 76.31% | 84.35% |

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
| simple_vote/metrics.json | f8ea8bd1d17797b8912ea16861d6f3547402ad2e6e95d539b123f7d6724c4452 | 3e60ec393312e1dd48c638951186eb271b4a02e60329f275d83bdce9ac927bc3 |
| results/lf_votes.csv | 0baa3a20e0e8b77a7d3fd52f636f643174749a36a21ef7e3ef9d649e16023762 | b66dc2489dd0974a2cb80c581cff38da1324c7caecc8a7a3a969c00144aa323f |
| simple_vote/weak_labels.csv | f080099d9050d6d373fc34cd109b5795a41f7afcab68f44c9a456c0d7578e5ac | 77cb43d571e47fb8ef9f263ff8fcd86edef6ef75558d2cd35685c71fab8c464f |

</details>
