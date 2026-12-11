# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 7174 | 938 |
| LF 覆盖 | 9579 → 9805 | 1209 → 1256 |
| LF 新增 / 丢失覆盖 | 552 / 326 | 88 / 41 |
| 聚合输出 | 9366 → 9658 | 1178 → 1234 |
| 新增 / 丢失输出 | 683 / 391 | 105 / 49 |
| 预测变化样本 | 1093 | 159 |
| 类别翻转 | 19 | 5 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 490 → 526 | 78 → 80 |
| 概率变化样本 | 1371 | 197 |
| 最大概率差的均值 | 0.027914 | 0.031973 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.52% | 42.88% |
| 全量 Macro-F1 | 54.68% | 57.21% |

验证集：修复 82 · 退化 23 · 新增误标 28


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 994 | 145 |
| lf_pos_mixed_overall_positive | 4429 | 554 |
| lf_neg_personal_disappointment | 319 | 47 |
| lf_neg_net_balance_v2 | 1378 | 184 |
| lf_neg_verdict_phrases_v2 | 873 | 127 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | bdcd16220c097783ce0d9555f7096526c3c40668e5d2136fc85c2f1479ea81d2 | 59ed321fca4111e8612c7af3842f970b4099f8e2fb060ffbeb3602fc88ca0794 |
| results/lf_votes.csv | ce4e6279ca7f34d736e457e4f1d02dcef04a81d838404bd0e1d736db0dacb024 | 9e2efd70494573efb1ed28148622765e73d8b2b7f1c15727aafd4cf344247bfe |
| simple_vote/weak_labels.csv | 5f7628a50233f65c07f86e6e3385471153c7140d5472b497d9a0a932edecce64 | 376181062b15eaddca23baaa03ab9b22493084bae3cdb20d30aa97fabf7a4015 |

</details>
