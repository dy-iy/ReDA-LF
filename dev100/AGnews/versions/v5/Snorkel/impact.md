# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 100 |
| 投票变化样本 | 9594 | 15 |
| LF 覆盖 | 55781 → 53693 | 73 → 71 |
| LF 新增 / 丢失覆盖 | 536 / 2624 | 1 / 3 |
| 聚合输出 | 55781 → 53693 | 73 → 71 |
| 新增 / 丢失输出 | 536 / 2624 | 1 / 3 |
| 预测变化样本 | 3837 | 5 |
| 类别翻转 | 677 | 1 |
| 投票未变但聚合预测变化 | 158 | 1 |
| LF 冲突 | 2412 → 1732 | 4 → 2 |
| 概率变化样本 | 49732 | 66 |
| 最大概率差的均值 | 0.060939 | 0.067749 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.00% | 68.00% |
| 全量 Macro-F1 | 76.79% | 79.06% |

验证集：修复 2 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 8090 | 11 |
| lf_business_finance_lexicon | 670 | 2 |
| lf_biz_jobs_corporate | 890 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cfc386d55ef1153d0203d8fa9be28b61ec32344bf108cb5fd9ede6a62a39e10d | 5f0830dcc0a3e406434fbf813e21fd7f1ab7ca81644e142386481d8159f44924 |
| results/lf_votes.csv | 175c2e799f5abff5c9834e3108ec60dbb8be4ade75dcb406dd32ddd4c34fa0a8 | 7a09d450076e420ade46dfcaaed2ffd3c83105fd4604459c6b27927233ab5572 |
| Snorkel/weak_labels.csv | 6b7d7de832921262b7c8bacc52a9c0538aab50a0f440691f0b6996a30addcee6 | 45cd45e49957c6fc375050f0e4c74e61f5f836d3f47164c01bbcc9fc5769b5bf |

</details>
