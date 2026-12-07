# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 500 | 71 |
| LF 覆盖 | 2397 → 2811 | 354 → 410 |
| LF 新增 / 丢失覆盖 | 414 / 0 | 56 / 0 |
| 聚合输出 | 2383 → 2789 | 351 → 406 |
| 新增 / 丢失输出 | 414 / 8 | 56 / 1 |
| 预测变化样本 | 422 | 57 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 25 → 33 | 4 → 5 |
| 概率变化样本 | 422 | 57 |
| 最大概率差的均值 | 0.015071 | 0.014250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.50% | 16.40% |
| 全量 Macro-F1 | 30.10% | 30.99% |

验证集：修复 19 · 退化 1 · 新增误标 37


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_hypothetical_reported_speech | 23 | 4 |
| lf_sexist_feminist_derogation | 19 | 4 |
| lf_sexist_sexual_use_target | 458 | 63 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e4d323b93d1fd9e4bd68b7878d565d16bc004c49cf163a96e6e8e23d8cacad50 | 50b54a7f21e69b38135bb8980acb57a9cddeb695f111071b858d3bc910728f7d |
| results/lf_votes.csv | 356b911ddbb9c2461ec0e887a864add6289ecd28de0b53b0026c483268072b8a | f72cc484ea460792dcb0566491a59d94e6d590d17f4104d146e0c28b6f5d90b4 |
| simple_vote/weak_labels.csv | d7b76fa0a7cdc30dc2be0aad07bd1d4d5df7177942a47ba501014dd588b2ed93 | 61cde9b4a70594493af01d395984d722c2cb818a1c582c01c7c4776c3e56e021 |

</details>
