# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 20528 | 2878 |
| LF 覆盖 | 30003 → 40005 | 3402 → 4976 |
| LF 新增 / 丢失覆盖 | 12100 / 2098 | 1877 / 303 |
| 聚合输出 | 30003 → 40005 | 3402 → 4976 |
| 新增 / 丢失输出 | 12100 / 2098 | 1877 / 303 |
| 预测变化样本 | 15320 | 2331 |
| 类别翻转 | 1122 | 151 |
| 投票未变但聚合预测变化 | 68 | 3 |
| LF 冲突 | 779 → 1453 | 82 → 140 |
| 概率变化样本 | 42103 | 5279 |
| 最大概率差的均值 | 0.112776 | 0.117879 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.32% | 37.41% |
| 全量 Macro-F1 | 36.94% | 52.40% |

验证集：修复 1784 · 退化 213 · 新增误标 227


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
| Snorkel/metrics.json | dd8488c49d5c180f0c1fbd4eb99e9276e61211c16dcac8d356df3bd95f8074df | 2ad3615efc97cf7d778afbfc4b98100bdce2c2d3937699a843ba09a039367bfd |
| results/lf_votes.csv | 15307b46c1ebfb009055a0d5a5f4b75192d131e04fa43704bafcb2995b991e61 | 8757573c02aa6b96d897294998dd1ff3c0a15ee2effe958988e3293927dbe6e8 |
| Snorkel/weak_labels.csv | a78b18645fc4447aaaf26460a0d014189a016632215f4418b23421ff423ca49b | 841be41e77c6b6aa5c3e70ed23b1145fd2d19a7a65eb84aa9d2017e3993c6faf |

</details>
