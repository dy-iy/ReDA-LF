# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 7078 | 876 |
| LF 覆盖 | 40005 → 44275 | 4976 → 5544 |
| LF 新增 / 丢失覆盖 | 4270 / 0 | 568 / 0 |
| 聚合输出 | 38974 → 42947 | 4877 → 5411 |
| 新增 / 丢失输出 | 4334 / 361 | 576 / 42 |
| 预测变化样本 | 4696 | 618 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1453 → 1897 | 140 → 191 |
| 概率变化样本 | 4797 | 628 |
| 最大概率差的均值 | 0.035465 | 0.037394 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.03% | 41.14% |
| 全量 Macro-F1 | 52.14% | 56.49% |

验证集：修复 517 · 退化 24 · 新增误标 59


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
| simple_vote/metrics.json | b930b65507d4b04e8a4e112bb95046cc86dd7e6f58b21f2cce88034bf0620f31 | 0a4561bcae919d0f8e1921c1715e6bf226fa874ca61ed46b0a8ded00efc0e5f7 |
| results/lf_votes.csv | 8757573c02aa6b96d897294998dd1ff3c0a15ee2effe958988e3293927dbe6e8 | 2708cb0d6dc12453f409bdc993bdba768b005052376ccda5acdbdf5d1bb51c81 |
| simple_vote/weak_labels.csv | be1da0efa08163176fd7008409c5a75b414e54c8434ee303405971206ad87de2 | 4c22b7e289d33ae29dfe28993ad7325070edd9ad34479458825f54c4c020ab98 |

</details>
