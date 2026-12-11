# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5215 | 676 |
| LF 覆盖 | 9805 → 10250 | 1256 → 1324 |
| LF 新增 / 丢失覆盖 | 534 / 89 | 75 / 7 |
| 聚合输出 | 9658 → 10109 | 1234 → 1301 |
| 新增 / 丢失输出 | 598 / 147 | 84 / 17 |
| 预测变化样本 | 769 | 103 |
| 类别翻转 | 24 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 526 → 624 | 80 → 91 |
| 概率变化样本 | 1048 | 145 |
| 最大概率差的均值 | 0.020081 | 0.021321 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.88% | 45.48% |
| 全量 Macro-F1 | 57.21% | 59.77% |

验证集：修复 74 · 退化 9 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_neg_contrast_verdict | 899 | 117 |
| lf_neg_disappointment_balance | 1627 | 223 |
| lf_neg_tail_net_v3 | 1015 | 147 |
| lf_pos_understated_praise | 2239 | 296 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 59ed321fca4111e8612c7af3842f970b4099f8e2fb060ffbeb3602fc88ca0794 | 84ee099ed75c523f55029f08303f85889357e542665badd81b5956cd726260ec |
| results/lf_votes.csv | 9e2efd70494573efb1ed28148622765e73d8b2b7f1c15727aafd4cf344247bfe | 34089fac69cd612b7169948fe3a283fa7c6fb0c775bafe7a69b25c616240a8ac |
| simple_vote/weak_labels.csv | 376181062b15eaddca23baaa03ab9b22493084bae3cdb20d30aa97fabf7a4015 | 649838cf2addc51a3bf09daeb2d9df4a54471ad3d94c80d8de789f856def0c95 |

</details>
