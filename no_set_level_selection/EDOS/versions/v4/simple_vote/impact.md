# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 413 | 69 |
| LF 覆盖 | 2394 → 2661 | 354 → 394 |
| LF 新增 / 丢失覆盖 | 289 / 22 | 46 / 6 |
| 聚合输出 | 2369 → 2639 | 349 → 392 |
| 新增 / 丢失输出 | 299 / 29 | 50 / 7 |
| 预测变化样本 | 328 | 57 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 29 → 25 | 5 → 3 |
| 概率变化样本 | 333 | 58 |
| 最大概率差的均值 | 0.011810 | 0.014417 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.85% | 17.85% |
| 全量 Macro-F1 | 27.90% | 30.49% |

验证集：修复 41 · 退化 1 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_report | 17 | 3 |
| lf_sexist_demeaning_trait | 28 | 8 |
| lf_sexist_absolute_generalization | 103 | 18 |
| lf_not_sexist_casual_banter | 254 | 38 |
| lf_sexist_violence_deserving | 20 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 06f21195d5ffafbffdeaa62ccad7f9fbc2e8886261f7e2820eff41d2e3a92859 | 062f8f9d106cb1aee14ac64eb7d329f8a965555ffdcda6d3b396a7b0b6f45b42 |
| results/lf_votes.csv | 26de70ae695cda1f26d65a8cf0ca8e8d895c9d540bf73667df02f53cbbba0764 | 518e7dafd5c60d8055c9ee13e53e75c4939f0af52e6db996dd8ed624f1d26ee0 |
| simple_vote/weak_labels.csv | 48a5207f3bcc2bf7a607eb5f293b8768a4041048c0d24e718722c0b4ce24ec0e | 83fd2a15399923e90d90933e8b87f81d8ade511ec1f60b2ec7707f66ffc71fbc |

</details>
