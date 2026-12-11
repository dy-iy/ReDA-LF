# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 7174 | 938 |
| LF 覆盖 | 9579 → 9805 | 1209 → 1256 |
| LF 新增 / 丢失覆盖 | 552 / 326 | 88 / 41 |
| 聚合输出 | 9579 → 9805 | 1209 → 1256 |
| 新增 / 丢失输出 | 552 / 326 | 88 / 41 |
| 预测变化样本 | 1023 | 147 |
| 类别翻转 | 145 | 18 |
| 投票未变但聚合预测变化 | 9 | 1 |
| LF 冲突 | 490 → 526 | 78 → 80 |
| 概率变化样本 | 6835 | 888 |
| 最大概率差的均值 | 0.033338 | 0.035439 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.00% | 43.20% |
| 全量 Macro-F1 | 54.79% | 57.24% |

验证集：修复 83 · 退化 28 · 新增误标 23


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
| Snorkel/metrics.json | 6475589a1ee4cf650c9a378adc2ef8444abcd9f45088ed7c2023a575b3f6a0f3 | 9996ad8903c9d4db6321c3f7dcba20907dd4015cc47ae912f22d47fe6970c814 |
| results/lf_votes.csv | ce4e6279ca7f34d736e457e4f1d02dcef04a81d838404bd0e1d736db0dacb024 | 9e2efd70494573efb1ed28148622765e73d8b2b7f1c15727aafd4cf344247bfe |
| Snorkel/weak_labels.csv | 7ba40cdc61087ff5c089f49394daaff31c513a27d1e4fb55e20bcaf7f55d3284 | c8e1c8254f5d70b9d7b96f147476aad63dda48593ea7de4316eb71d8525d2ed2 |

</details>
