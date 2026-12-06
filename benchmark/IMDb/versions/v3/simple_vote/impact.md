# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6594 | 826 |
| LF 覆盖 | 10345 → 11880 | 1293 → 1479 |
| LF 新增 / 丢失覆盖 | 1535 / 0 | 186 / 0 |
| 聚合输出 | 10066 → 11439 | 1251 → 1406 |
| 新增 / 丢失输出 | 1640 / 267 | 198 / 43 |
| 预测变化样本 | 1928 | 246 |
| 类别翻转 | 21 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 487 → 912 | 72 → 136 |
| 概率变化样本 | 2203 | 283 |
| 最大概率差的均值 | 0.048197 | 0.048471 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.64% | 50.12% |
| 全量 Macro-F1 | 57.56% | 64.12% |

验证集：修复 178 · 退化 16 · 新增误标 25


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 884 | 107 |
| lf_neg_lex_contrast_tail | 3895 | 532 |
| lf_neg_regret_counterfactual | 1393 | 179 |
| lf_pos_worth_watching | 1970 | 224 |
| lf_neg_dissent_positive_reviews | 124 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dddc221f58766f5cccc5e98f9c5c789043d2ee551012acb90a15780c8af4f88d | 9d56397913d8d0e41764dcbfecc7c79b1c2eba1ddf0bd06e9951678c80d83354 |
| results/lf_votes.csv | 11a54c69b4d332a4017702642bc9a041a290d68edfbba8d06f5ac89b5e8e85e6 | f940e57bdf24964b9b084311c28e2481e0da707241d2daed3c1d01f668ec5987 |
| simple_vote/weak_labels.csv | 7f2c5be1d8d89ea10771fa9425182bf689439f7ecc389ce9cdb1f21ab9a501e9 | 4c51ec00cfc2e61da0b79f4fdb12b5f2df5f1710182c3a190ad5e956246c2402 |

</details>
