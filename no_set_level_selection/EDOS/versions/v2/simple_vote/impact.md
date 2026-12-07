# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1918 | 286 |
| LF 覆盖 | 288 → 2173 | 46 → 332 |
| LF 新增 / 丢失覆盖 | 1885 / 0 | 286 / 0 |
| 聚合输出 | 286 → 2151 | 46 → 327 |
| 新增 / 丢失输出 | 1865 / 0 | 281 / 0 |
| 预测变化样本 | 1865 | 281 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 22 | 0 → 5 |
| 概率变化样本 | 1865 | 281 |
| 最大概率差的均值 | 0.066607 | 0.070250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.25% | 14.65% |
| 全量 Macro-F1 | 6.68% | 24.37% |

验证集：修复 248 · 退化 0 · 新增误标 33


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_report | 1611 | 230 |
| lf_sexist_demeaning_trait | 315 | 58 |
| lf_sexist_generalized_negative | 28 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4477468300470c42980c3a0d0523b3b4a2177f0f1bed80526177b275254d9bc0 | ff5adc0e2f2d2cd85641d649577655f372a41ea063f38d97d1746023c54cf8a4 |
| results/lf_votes.csv | f124034edee5f242c93cf3338d80f1de71b179a050f31cdc974cb2f897fda13f | a4d4dce63b93d06d135dbfa5e306d2f37cd6b4122a2295d48eef64c648fae9eb |
| simple_vote/weak_labels.csv | 0f88a3c0d29cba0b374f334fd054b896f1ebdb1345a0b808a3d5cf04463da48a | f83764456887259b320d2da779d2363e168d91432a7af83c7fa13ff2eb92bf5c |

</details>
