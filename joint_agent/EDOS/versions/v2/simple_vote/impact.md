# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1284 | 182 |
| LF 覆盖 | 288 → 1558 | 46 → 227 |
| LF 新增 / 丢失覆盖 | 1270 / 0 | 181 / 0 |
| 聚合输出 | 286 → 1554 | 46 → 227 |
| 新增 / 丢失输出 | 1270 / 2 | 181 / 0 |
| 预测变化样本 | 1272 | 181 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 6 | 0 → 0 |
| 概率变化样本 | 1274 | 181 |
| 最大概率差的均值 | 0.045476 | 0.045250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.25% | 10.80% |
| 全量 Macro-F1 | 6.68% | 16.81% |

验证集：修复 171 · 退化 0 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_res_zero_informational_url | 1244 | 178 |
| lf_res_one_generalized_negative | 20 | 3 |
| lf_res_zero_condemn_sexism | 29 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4477468300470c42980c3a0d0523b3b4a2177f0f1bed80526177b275254d9bc0 | 3dcb94b122b3ece5cf386310a0016064e206d4de01eb16985a5605767660f256 |
| results/lf_votes.csv | f124034edee5f242c93cf3338d80f1de71b179a050f31cdc974cb2f897fda13f | c8ef7422cd57a34f8e4b8cfd998481be9a9a358d5eaa1e59985b063769ab105c |
| simple_vote/weak_labels.csv | 0f88a3c0d29cba0b374f334fd054b896f1ebdb1345a0b808a3d5cf04463da48a | d1270efbfe31a0bfdf0cf8e7bf4fe3b5ea9dfc8fef43d84bb51918ea47f56a33 |

</details>
