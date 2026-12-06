# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 100 |
| 投票变化样本 | 10614 | 58 |
| LF 覆盖 | 2815 → 11076 | 20 → 63 |
| LF 新增 / 丢失覆盖 | 8261 / 0 | 43 / 0 |
| 聚合输出 | 2815 → 11076 | 20 → 63 |
| 新增 / 丢失输出 | 8261 / 0 | 43 / 0 |
| 预测变化样本 | 8309 | 44 |
| 类别翻转 | 48 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 511 | 2 → 5 |
| 概率变化样本 | 11076 | 63 |
| 最大概率差的均值 | 0.206668 | 0.242794 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.00% | 58.00% |
| 全量 Macro-F1 | 30.01% | 71.16% |

验证集：修复 41 · 退化 1 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_res_neg_net_lexicon | 2249 | 17 |
| lf_res_pos_net_lexicon | 6104 | 25 |
| lf_res_neg_concession_verdict | 1475 | 12 |
| lf_res_pos_worth_endorse | 2646 | 14 |
| lf_res_neg_potential_waste | 1228 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 834bc0a3412c411dd3d3c40a48cba11bf52d157d2d39d6584413ab7060b88931 | f56d93ceb59f801d2db80f0f31e3c89de32fbde3a6cdee3bff86d0141cfd1580 |
| results/lf_votes.csv | 1ad14e6a112e069cdea30479d0471fd48406cf54536ee9164bee9e5c569a3081 | 825ea7348cc7e9125e6fe9500eac5f122db983caf7046b26165bdd5df45b9ffd |
| Snorkel/weak_labels.csv | 476e93a6c499ff381927460ad7444139e21dc137407884d113df2a99c4db4aa1 | 4adaa998a37325b2970104a3e87c56032ecce827e8ad97d1b15e6a9107020835 |

</details>
