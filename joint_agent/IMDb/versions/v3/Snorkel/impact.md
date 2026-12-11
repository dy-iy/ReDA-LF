# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 7066 | 920 |
| LF 覆盖 | 8071 → 9579 | 1010 → 1209 |
| LF 新增 / 丢失覆盖 | 1508 / 0 | 199 / 0 |
| 聚合输出 | 8071 → 9579 | 1010 → 1209 |
| 新增 / 丢失输出 | 1508 / 0 | 199 / 0 |
| 预测变化样本 | 1699 | 231 |
| 类别翻转 | 191 | 32 |
| 投票未变但聚合预测变化 | 51 | 7 |
| LF 冲突 | 242 → 490 | 41 → 78 |
| 概率变化样本 | 9543 | 1205 |
| 最大概率差的均值 | 0.076635 | 0.078349 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.32% | 41.00% |
| 全量 Macro-F1 | 48.12% | 54.79% |

验证集：修复 188 · 退化 21 · 新增误标 43


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_tail_net_verdict | 1582 | 219 |
| lf_neg_potential_failure | 675 | 100 |
| lf_pos_final_verdict | 1621 | 198 |
| lf_neg_deterrent_phrase | 1210 | 158 |
| lf_pos_enjoyment_tail | 3264 | 417 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3ea46b0b2600f3551abdc9a16ae2da90e99c5a330a99cf9e41f4b4ab2380deb5 | 6475589a1ee4cf650c9a378adc2ef8444abcd9f45088ed7c2023a575b3f6a0f3 |
| results/lf_votes.csv | f9cadb3521b378703a50fedc13868b2ee9fac1fd6db28e336bb75aa7b7625d19 | ce4e6279ca7f34d736e457e4f1d02dcef04a81d838404bd0e1d736db0dacb024 |
| Snorkel/weak_labels.csv | f3c598ecb35f8422640382cd36bf80d366e4226345301cb34d4f07554910f553 | 7ba40cdc61087ff5c089f49394daaff31c513a27d1e4fb55e20bcaf7f55d3284 |

</details>
