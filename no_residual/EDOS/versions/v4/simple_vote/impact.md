# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1141 | 158 |
| LF 覆盖 | 1565 → 2397 | 238 → 354 |
| LF 新增 / 丢失覆盖 | 901 / 69 | 125 / 9 |
| 聚合输出 | 1556 → 2383 | 238 → 351 |
| 新增 / 丢失输出 | 903 / 76 | 124 / 11 |
| 预测变化样本 | 990 | 137 |
| 类别翻转 | 11 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 13 → 25 | 0 → 4 |
| 概率变化样本 | 995 | 138 |
| 最大概率差的均值 | 0.035720 | 0.034917 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.35% | 15.50% |
| 全量 Macro-F1 | 20.32% | 30.10% |

验证集：修复 106 · 退化 3 · 新增误标 20


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_female_negative_lexicon | 737 | 92 |
| lf_not_sexist_profanity_no_female | 28 | 4 |
| lf_new_neutral_report_or_quote | 353 | 64 |
| lf_new_women_are_negative_predicate | 59 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 946a984605d7f5bc7d06e77af0affa0975a8d10a0502d66e8a75decacc72a97b | e4d323b93d1fd9e4bd68b7878d565d16bc004c49cf163a96e6e8e23d8cacad50 |
| results/lf_votes.csv | aaffc72de0eae9670741b37d031933000e77b8ffa7820e767cded6566343290d | 356b911ddbb9c2461ec0e887a864add6289ecd28de0b53b0026c483268072b8a |
| simple_vote/weak_labels.csv | f2900a5c8af744fced54f04853015dbf0eaa1e8095708c76880bb6d35525d98a | d7b76fa0a7cdc30dc2be0aad07bd1d4d5df7177942a47ba501014dd588b2ed93 |

</details>
