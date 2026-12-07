# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 5790 | 922 |
| LF 覆盖 | 44275 → 45463 | 5544 → 5804 |
| LF 新增 / 丢失覆盖 | 1188 / 0 | 260 / 0 |
| 聚合输出 | 44275 → 45463 | 5544 → 5804 |
| 新增 / 丢失输出 | 1188 / 0 | 260 / 0 |
| 预测变化样本 | 1579 | 327 |
| 类别翻转 | 391 | 67 |
| 投票未变但聚合预测变化 | 150 | 21 |
| LF 冲突 | 1897 → 2077 | 191 → 230 |
| 概率变化样本 | 45463 | 5804 |
| 最大概率差的均值 | 0.036421 | 0.043608 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.70% | 43.38% |
| 全量 Macro-F1 | 56.85% | 58.38% |

验证集：修复 235 · 退化 33 · 新增误标 71


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_device_format | 1592 | 220 |
| lf_world_asia_trade_disaster | 83 | 66 |
| lf_business_holiday_retail | 131 | 84 |
| lf_world_diplomacy_org | 2489 | 358 |
| lf_business_deal_finance | 1529 | 199 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 75adbc7b2fa4108c823392e604fb05fe36885a43ece53694c48af5b7896612af | 58aa41080f5957fcd78ab17eca2054be394504b9cab2d9d652f89656777d38c5 |
| results/lf_votes.csv | 2708cb0d6dc12453f409bdc993bdba768b005052376ccda5acdbdf5d1bb51c81 | f616dda273b4c4f3b3841d4edc1df2f0369ac7a4d2465ecaf4fa7cc61ec6efaa |
| Snorkel/weak_labels.csv | d1d1926849f915e425fd9d477b5ef34661629c4a69702d8a9f9ea46f6c5eb91c | 922c93ff6d3050159ca110b4d1545a52f43680255e0b2001945d30a2fc7d3fc0 |

</details>
