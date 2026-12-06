# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 100 |
| 投票变化样本 | 45580 | 61 |
| LF 覆盖 | 30003 → 54427 | 34 → 67 |
| LF 新增 / 丢失覆盖 | 24770 / 346 | 34 / 1 |
| 聚合输出 | 30003 → 54427 | 34 → 67 |
| 新增 / 丢失输出 | 24770 / 346 | 34 / 1 |
| 预测变化样本 | 25790 | 35 |
| 类别翻转 | 674 | 0 |
| 投票未变但聚合预测变化 | 81 | 0 |
| LF 冲突 | 779 → 2745 | 0 → 6 |
| 概率变化样本 | 54773 | 68 |
| 最大概率差的均值 | 0.284576 | 0.335244 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.00% | 57.00% |
| 全量 Macro-F1 | 39.56% | 66.59% |

验证集：修复 30 · 退化 0 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_technology_computing | 1722 | 2 |
| lf_sports_match_lexicon | 16626 | 28 |
| lf_business_finance_lexicon | 9105 | 10 |
| lf_tech_consumer_digital | 7445 | 11 |
| lf_world_security_diplomacy | 13481 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9411ada225d3534ace51cca0d9d82599b44c439b6ca8c671156bd74bf2be99a7 | 564f26e9f51865d49d142d80d5ab2479d16df1d8cf38927073beb2492a1e3d3d |
| results/lf_votes.csv | e2f5b8d3f8e21a03ec3edce9a4f2b7b97fa151d23de84146e02a0118617bc971 | 5140e2ee41d7630636525193e3564a635fe8bb9c4986824da1857b6b75039d65 |
| Snorkel/weak_labels.csv | d25a98c56d5a5e2a3f3f519c49569f0206f491e43f2b95bd051deec4b80b352e | b8fd27a875344145a64c6200cc2c04959b36132196ef9c5dea6be7f58f8ad460 |

</details>
