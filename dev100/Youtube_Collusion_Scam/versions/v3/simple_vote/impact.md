# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 100 |
| 投票变化样本 | 241 | 25 |
| LF 覆盖 | 548 → 647 | 54 → 66 |
| LF 新增 / 丢失覆盖 | 99 / 0 | 12 / 0 |
| 聚合输出 | 543 → 639 | 54 → 66 |
| 新增 / 丢失输出 | 100 / 4 | 12 / 0 |
| 预测变化样本 | 105 | 12 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 14 | 0 → 1 |
| 概率变化样本 | 108 | 13 |
| 最大概率差的均值 | 0.042569 | 0.063333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 54.00% | 66.00% |
| 全量 Macro-F1 | 68.11% | 79.52% |

验证集：修复 12 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_casual_banter_disagreement | 74 | 11 |
| lf_loss_hindsight_admission | 32 | 4 |
| lf_macro_cycle_analysis_no_pitch | 43 | 6 |
| lf_self_custody_security_advice | 23 | 2 |
| lf_conversion_skeptic_testimony | 98 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | eab933a45d880faf212fc0535091e026633e8ccfc5ff3bd5415c5bf1e3471ea6 | d532d1a5784e729bb15e48e1cd63da26484bd205f697fff2798b483a9e9b7d53 |
| results/lf_votes.csv | a8a72c0ee279a93c49ffc63b30f47c4129f3bbbad1e7f66dc2b192cff1ae91d9 | de46e614757efda6653018ba419f8c6c2ed2734a9ba524758b1a4296794b2f1a |
| simple_vote/weak_labels.csv | f68669d0c5dbc73f8f66037c25e9ca196afb39e242126c42641f1d4378ca62d7 | 2fddc27ee43219649f30d3eec5e9c1a5a8bc27c6deaf4fc6805f90dedb0313d5 |

</details>
