# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 370 | 23 |
| LF 覆盖 | 857 → 1051 | 89 → 95 |
| LF 新增 / 丢失覆盖 | 204 / 10 | 7 / 1 |
| 聚合输出 | 857 → 1051 | 89 → 95 |
| 新增 / 丢失输出 | 204 / 10 | 7 / 1 |
| 预测变化样本 | 218 | 12 |
| 类别翻转 | 4 | 4 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 5 → 4 | 1 → 0 |
| 概率变化样本 | 889 | 82 |
| 最大概率差的均值 | 0.072128 | 0.069671 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.50% | 76.67% |
| 全量 Macro-F1 | 75.73% | 85.22% |

验证集：修复 11 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_affection_eval | 17 | 6 |
| lf_checkout_share_youtube | 285 | 16 |
| lf_domain_bait_pointer | 78 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5a0c488f7508e6363424acc70cac46349524e70038e0b6c0adff627a1fe5d4dc | e24705171ffe4746b3d6fc2dcde6f6d2fc7bc70a436bcef0d2a28ae4221f5ba8 |
| results/lf_votes.csv | 573fefba05deb1ce6f5ad3f9a49efb64b362845457c2a8769de23f6fe0c3d205 | 684190e7536f637b3b3ccfa9271df7b1d1dc83f5b21be48a55ab2700b9e34253 |
| Snorkel/weak_labels.csv | bf9992e87640bfa6d0e0193aea7753380405fdd859fd976090b679f0aff37867 | f49775709655a901b83471dfebdb3fc42520f26c785f6607c7c2ae2eb75c2293 |

</details>
