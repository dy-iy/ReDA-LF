# v6 → v7 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10639 | 1403 |
| LF 覆盖 | 20704 → 21604 | 2675 → 2788 |
| LF 新增 / 丢失覆盖 | 900 / 0 | 113 / 0 |
| 聚合输出 | 20704 → 21604 | 2675 → 2788 |
| 新增 / 丢失输出 | 900 / 0 | 113 / 0 |
| 预测变化样本 | 1251 | 148 |
| 类别翻转 | 351 | 35 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 2653 → 3139 | 336 → 389 |
| 概率变化样本 | 13264 | 1666 |
| 最大概率差的均值 | 0.029067 | 0.029063 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.00% | 63.08% |
| 全量 Macro-F1 | 70.75% | 71.87% |

验证集：修复 104 · 退化 25 · 新增误标 44


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_redirect_pattern | 1991 | 245 |
| lf_neg_wait_service_lexicon | 975 | 114 |
| lf_neg_lukewarm_disappoint | 1436 | 201 |
| lf_pos_experience_praise | 6553 | 878 |
| lf_pos_exceeded_hype | 1223 | 168 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 648fc20e35d8058d35d59f08404aed0c4d201df699791ccd97ede09aff0e58ac | 14d5ce4ada2779f2cdcf17f82b1aab10c67e82f1b0fc9080b68706369819c8f2 |
| results/lf_votes.csv | 75c18e7275ca18f3a8defd6c8ebde52320fc8bb9e431a0bc347184af16f8d393 | a03c96504ea964b4b7ae88d4fbf715d05f61fcfc02d9183393e37894a7eebecf |
| Snorkel/weak_labels.csv | 42f706387dcbb31d182cf832ed0437c473d76ada9f8054ee27ecb1e24eaab2c9 | cdb3f0ba7c05e82844e56c22f8fce69d3cb2cbef6f7c9f6202d5a51bfa59124c |

</details>
