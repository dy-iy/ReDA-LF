# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 100 |
| 投票变化样本 | 470 | 45 |
| LF 覆盖 | 309 → 548 | 34 → 54 |
| LF 新增 / 丢失覆盖 | 245 / 6 | 20 / 0 |
| 聚合输出 | 309 → 543 | 34 → 54 |
| 新增 / 丢失输出 | 243 / 9 | 20 / 0 |
| 预测变化样本 | 253 | 21 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 6 | 0 → 0 |
| 概率变化样本 | 254 | 21 |
| 最大概率差的均值 | 0.101380 | 0.110000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.00% | 54.00% |
| 全量 Macro-F1 | 48.08% | 68.11% |

验证集：修复 21 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_independent_risk_discussion | 10 | 2 |
| lf_profit_testimony_polarity | 319 | 31 |
| lf_impersonation_scam_warning | 85 | 8 |
| lf_price_target_speculation_thread | 31 | 5 |
| lf_wealth_transformation_testimonial | 79 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | aa066d3973ae91d7eea62b714ce12f9c1fc85b3a565164c7f28b56900f718200 | eab933a45d880faf212fc0535091e026633e8ccfc5ff3bd5415c5bf1e3471ea6 |
| results/lf_votes.csv | a10b07bce66863c10299e6e7aaeeed1fbd5cccef550a2817e35026986e5579dc | a8a72c0ee279a93c49ffc63b30f47c4129f3bbbad1e7f66dc2b192cff1ae91d9 |
| simple_vote/weak_labels.csv | 1399c3333eda503a0c0cbaa81b8a0877bb9a2002a09e4aa137a552a5dbf720f4 | f68669d0c5dbc73f8f66037c25e9ca196afb39e242126c42641f1d4378ca62d7 |

</details>
