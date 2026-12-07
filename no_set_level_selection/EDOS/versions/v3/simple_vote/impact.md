# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 361 | 52 |
| LF 覆盖 | 2173 → 2394 | 332 → 354 |
| LF 新增 / 丢失覆盖 | 228 / 7 | 28 / 6 |
| 聚合输出 | 2151 → 2369 | 327 → 349 |
| 新增 / 丢失输出 | 229 / 11 | 28 / 6 |
| 预测变化样本 | 240 | 34 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 22 → 29 | 5 → 5 |
| 概率变化样本 | 243 | 34 |
| 最大概率差的均值 | 0.008601 | 0.008500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 14.65% | 15.85% |
| 全量 Macro-F1 | 24.37% | 27.90% |

验证集：修复 24 · 退化 0 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_report | 7 | 5 |
| lf_sexist_generalized_negative | 13 | 2 |
| lf_sexist_degrading_female_noun | 243 | 31 |
| lf_sexist_negative_women_generalization | 112 | 15 |
| lf_sexist_female_stereotype | 14 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ff5adc0e2f2d2cd85641d649577655f372a41ea063f38d97d1746023c54cf8a4 | 06f21195d5ffafbffdeaa62ccad7f9fbc2e8886261f7e2820eff41d2e3a92859 |
| results/lf_votes.csv | a4d4dce63b93d06d135dbfa5e306d2f37cd6b4122a2295d48eef64c648fae9eb | 26de70ae695cda1f26d65a8cf0ca8e8d895c9d540bf73667df02f53cbbba0764 |
| simple_vote/weak_labels.csv | f83764456887259b320d2da779d2363e168d91432a7af83c7fa13ff2eb92bf5c | 48a5207f3bcc2bf7a607eb5f293b8768a4041048c0d24e718722c0b4ce24ec0e |

</details>
