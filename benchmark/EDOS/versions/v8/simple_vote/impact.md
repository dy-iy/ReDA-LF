# v7 → v8 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 478 | 73 |
| LF 覆盖 | 5795 → 5689 | 836 → 822 |
| LF 新增 / 丢失覆盖 | 135 / 241 | 20 / 34 |
| 聚合输出 | 5715 → 5633 | 823 → 816 |
| 新增 / 丢失输出 | 170 / 252 | 27 / 34 |
| 预测变化样本 | 422 | 61 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 83 → 59 | 13 → 6 |
| 概率变化样本 | 423 | 61 |
| 最大概率差的均值 | 0.015024 | 0.015250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.95% | 37.95% |
| 全量 Macro-F1 | 46.93% | 48.31% |

验证集：修复 18 · 退化 18 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_no_female_reference | 369 | 56 |
| lf_sexist_gendered_identity_insult | 9 | 4 |
| lf_sexist_dehumanizing_female_animal | 41 | 3 |
| lf_sexist_women_inferiority_comparison | 17 | 3 |
| lf_not_sexist_gender_question_no_insult | 42 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 15778c267962ef89bb64bcdb81f404130169cd6cf894e73246bff095a1d69dbb | 56a80c7a29b0dd86b2c20e930bd6a9086b816acc3ef6e861e63c9f72b27421c4 |
| results/lf_votes.csv | 4785e381ae0e018e54da2f3787153e68feb306a8e2af263f85f718b1319d8ea3 | ddb4eb128a8bb66d0d952cfdfda5d088399f72e02da0c58eb0ae8468f62920aa |
| simple_vote/weak_labels.csv | a6bc9006946f75f927ae0d56f0de75214cefdafc047316fe543c5b2771797c5a | 6b56e5635c07e7fd3a0544bad2569a1e515753276d2371e6cb7cf6b121e8f036 |

</details>
