# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 42 | 5 |
| LF 覆盖 | 1051 → 1057 | 95 → 98 |
| LF 新增 / 丢失覆盖 | 6 / 0 | 3 / 0 |
| 聚合输出 | 1051 → 1057 | 95 → 98 |
| 新增 / 丢失输出 | 6 / 0 | 3 / 0 |
| 预测变化样本 | 7 | 3 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 25 | 0 → 1 |
| 概率变化样本 | 464 | 47 |
| 最大概率差的均值 | 0.002774 | 0.010716 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.67% | 78.33% |
| 全量 Macro-F1 | 85.22% | 85.93% |

验证集：修复 2 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_comment_upvote_bait | 27 | 3 |
| lf_nostalgia_year_viewing | 9 | 1 |
| lf_search_checkout_cover | 6 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e24705171ffe4746b3d6fc2dcde6f6d2fc7bc70a436bcef0d2a28ae4221f5ba8 | 1803c4a2286123ca67da680429ce1dba6e25857271b58db458cc8b76b9835082 |
| results/lf_votes.csv | 684190e7536f637b3b3ccfa9271df7b1d1dc83f5b21be48a55ab2700b9e34253 | 9c814d42212717bb72436935fc4fb63899aacda307042d7c43ec581a120087bc |
| Snorkel/weak_labels.csv | f49775709655a901b83471dfebdb3fc42520f26c785f6607c7c2ae2eb75c2293 | d172edb661f90cb1fe5037f615ade8e5e75d39185d32fc64c22b27aadff5f446 |

</details>
