# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 7078 | 876 |
| LF 覆盖 | 40005 → 44275 | 4976 → 5544 |
| LF 新增 / 丢失覆盖 | 4270 / 0 | 568 / 0 |
| 聚合输出 | 40005 → 44275 | 4976 → 5544 |
| 新增 / 丢失输出 | 4270 / 0 | 568 / 0 |
| 预测变化样本 | 4544 | 596 |
| 类别翻转 | 274 | 28 |
| 投票未变但聚合预测变化 | 70 | 18 |
| LF 冲突 | 1453 → 1897 | 140 → 191 |
| 概率变化样本 | 44275 | 5544 |
| 最大概率差的均值 | 0.031541 | 0.031459 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.41% | 41.70% |
| 全量 Macro-F1 | 52.40% | 56.85% |

验证集：修复 520 · 退化 5 · 新增误标 65


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_web_security | 2883 | 371 |
| lf_world_casualty_incident | 1905 | 193 |
| lf_business_executive_appointment | 978 | 159 |
| lf_business_bankruptcy_layoffs | 924 | 70 |
| lf_business_retail_spending | 488 | 90 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2ad3615efc97cf7d778afbfc4b98100bdce2c2d3937699a843ba09a039367bfd | 75adbc7b2fa4108c823392e604fb05fe36885a43ece53694c48af5b7896612af |
| results/lf_votes.csv | 8757573c02aa6b96d897294998dd1ff3c0a15ee2effe958988e3293927dbe6e8 | 2708cb0d6dc12453f409bdc993bdba768b005052376ccda5acdbdf5d1bb51c81 |
| Snorkel/weak_labels.csv | 841be41e77c6b6aa5c3e70ed23b1145fd2d19a7a65eb84aa9d2017e3993c6faf | d1d1926849f915e425fd9d477b5ef34661629c4a69702d8a9f9ea46f6c5eb91c |

</details>
