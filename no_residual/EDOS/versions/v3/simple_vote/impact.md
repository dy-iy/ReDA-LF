# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 986 | 154 |
| LF 覆盖 | 1245 → 1565 | 190 → 238 |
| LF 新增 / 丢失覆盖 | 359 / 39 | 55 / 7 |
| 聚合输出 | 1235 → 1556 | 190 → 238 |
| 新增 / 丢失输出 | 363 / 42 | 55 / 7 |
| 预测变化样本 | 405 | 62 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 10 → 13 | 0 → 0 |
| 概率变化样本 | 406 | 62 |
| 最大概率差的均值 | 0.014417 | 0.015500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 8.25% | 10.35% |
| 全量 Macro-F1 | 14.96% | 20.32% |

验证集：修复 45 · 退化 3 · 新增误标 10


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_general_profanity | 58 | 11 |
| lf_sexist_female_negative_lexicon | 172 | 24 |
| lf_sexist_universal_generalization | 71 | 14 |
| lf_sexist_commodification | 21 | 7 |
| lf_not_sexist_profanity_no_female | 690 | 103 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 044f9eea547da8897d048d9bccbf95f7c9a3caf7ff048546cd506eea13c83764 | 946a984605d7f5bc7d06e77af0affa0975a8d10a0502d66e8a75decacc72a97b |
| results/lf_votes.csv | 9d7ca71377ad32b00e226776be179f7430cf5e701ecf564cf5b3de6988a5f203 | aaffc72de0eae9670741b37d031933000e77b8ffa7820e767cded6566343290d |
| simple_vote/weak_labels.csv | 2add286f6fac18246475512238495d04966718f2c08b0b4cfa999610c3399de3 | f2900a5c8af744fced54f04853015dbf0eaa1e8095708c76880bb6d35525d98a |

</details>
