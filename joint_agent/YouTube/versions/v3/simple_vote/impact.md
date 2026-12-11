# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 370 | 23 |
| LF 覆盖 | 857 → 1051 | 89 → 95 |
| LF 新增 / 丢失覆盖 | 204 / 10 | 7 / 1 |
| 聚合输出 | 854 → 1048 | 88 → 95 |
| 新增 / 丢失输出 | 206 / 12 | 8 / 1 |
| 预测变化样本 | 219 | 12 |
| 类别翻转 | 1 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 4 | 1 → 0 |
| 概率变化样本 | 219 | 12 |
| 最大概率差的均值 | 0.065045 | 0.062500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.50% | 76.67% |
| 全量 Macro-F1 | 76.08% | 85.22% |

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
| simple_vote/metrics.json | 8d8412892e9d1d7255e5d3f1e84615b739d979dee1f4a5874c65cfc2914590e7 | 2b43b3de2f31b7ad1d371848fbca86cb53c3eac32f3c7660a95c8fdd80e33936 |
| results/lf_votes.csv | 573fefba05deb1ce6f5ad3f9a49efb64b362845457c2a8769de23f6fe0c3d205 | 684190e7536f637b3b3ccfa9271df7b1d1dc83f5b21be48a55ab2700b9e34253 |
| simple_vote/weak_labels.csv | 9a2ab5c667ed71b30ce00e85ae7daee9ae5242f51a109ac29eb41e9bd26848cd | 9c6b87b85339b52accdb95f03150b86684fe2e4f64dc2a12fe505f762128c360 |

</details>
