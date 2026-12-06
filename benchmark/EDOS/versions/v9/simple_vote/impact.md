# v8 → v9 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 641 | 91 |
| LF 覆盖 | 5689 → 6073 | 822 → 880 |
| LF 新增 / 丢失覆盖 | 397 / 13 | 63 / 5 |
| 聚合输出 | 5633 → 6023 | 816 → 874 |
| 新增 / 丢失输出 | 413 / 23 | 66 / 8 |
| 预测变化样本 | 436 | 74 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 59 → 58 | 6 → 8 |
| 概率变化样本 | 439 | 75 |
| 最大概率差的均值 | 0.015542 | 0.018500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.95% | 40.50% |
| 全量 Macro-F1 | 48.31% | 50.04% |

验证集：修复 53 · 退化 2 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_no_female_reference | 30 | 7 |
| lf_sexist_quantified_female_negative | 28 | 3 |
| lf_not_sexist_casual_gender_chat | 584 | 81 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 56a80c7a29b0dd86b2c20e930bd6a9086b816acc3ef6e861e63c9f72b27421c4 | 5df053cec305d46872f78d2c19bfddba7e319c6208238bf8ca0bf64ded3a7721 |
| results/lf_votes.csv | ddb4eb128a8bb66d0d952cfdfda5d088399f72e02da0c58eb0ae8468f62920aa | f916dd614245280edfb1ee8f22163684197a3e47e99cbe0ce63c353ce38f5468 |
| simple_vote/weak_labels.csv | 6b56e5635c07e7fd3a0544bad2569a1e515753276d2371e6cb7cf6b121e8f036 | d6429b17381d15c723fc0fc241a74802c17c7914bd9fd74d913c281a89a16a2b |

</details>
