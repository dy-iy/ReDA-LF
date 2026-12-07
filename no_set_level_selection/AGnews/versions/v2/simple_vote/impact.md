# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 20528 | 2878 |
| LF 覆盖 | 30003 → 40005 | 3402 → 4976 |
| LF 新增 / 丢失覆盖 | 12100 / 2098 | 1877 / 303 |
| 聚合输出 | 29241 → 38974 | 3324 → 4877 |
| 新增 / 丢失输出 | 12446 / 2713 | 1915 / 362 |
| 预测变化样本 | 15389 | 2333 |
| 类别翻转 | 230 | 56 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 779 → 1453 | 82 → 140 |
| 概率变化样本 | 15619 | 2362 |
| 最大概率差的均值 | 0.117722 | 0.144550 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.07% | 37.03% |
| 全量 Macro-F1 | 36.70% | 52.14% |

验证集：修复 1763 · 退化 207 · 新增误标 206


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 3581 | 587 |
| lf_sports_score_context | 6240 | 1084 |
| lf_business_market_lexicon | 6828 | 753 |
| lf_tech_consumer_hardware | 2701 | 346 |
| lf_business_corporate_action | 2558 | 313 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 751e3cc55dd51d3f23c4dec53bac8f1bdf05f6ae21f3ec17c2fff665905e5606 | b930b65507d4b04e8a4e112bb95046cc86dd7e6f58b21f2cce88034bf0620f31 |
| results/lf_votes.csv | 15307b46c1ebfb009055a0d5a5f4b75192d131e04fa43704bafcb2995b991e61 | 8757573c02aa6b96d897294998dd1ff3c0a15ee2effe958988e3293927dbe6e8 |
| simple_vote/weak_labels.csv | 4e83f4e38a225f341dd0dcaf594bdb000da387691e054fe83349b420723642b6 | be1da0efa08163176fd7008409c5a75b414e54c8434ee303405971206ad87de2 |

</details>
