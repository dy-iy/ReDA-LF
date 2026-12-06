# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 200 |
| 投票变化样本 | 260 | 9 |
| LF 覆盖 | 2810 → 2877 | 136 → 141 |
| LF 新增 / 丢失覆盖 | 67 / 0 | 5 / 0 |
| 聚合输出 | 2810 → 2877 | 136 → 141 |
| 新增 / 丢失输出 | 67 / 0 | 5 / 0 |
| 预测变化样本 | 67 | 5 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 49 | 1 → 1 |
| 概率变化样本 | 755 | 40 |
| 最大概率差的均值 | 0.003183 | 0.005847 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.50% | 70.00% |
| 全量 Macro-F1 | 85.96% | 87.86% |

验证集：修复 5 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_commercial_disclosure | 30 | 2 |
| lf_ham_personal_logistics_place | 96 | 3 |
| lf_ham_casual_imperative_advice | 61 | 2 |
| lf_ham_casual_greeting_tc | 81 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d6d5da43b6ebd7a9d458003f0a9696956d62cb515ebb38895ae6d05f97221744 | a6f09324bf9e13fd57b516219fd65ee1b4f520d89f4ff4b0bce891ff4f3a360f |
| results/lf_votes.csv | c21b16a19685f4547f0ee018447722b4005d73804300a407cc0309792326e5f8 | 2b13eddfe63fc7df97dc30fc5d1f72cd409bedaa693dcf80ce9bdc134f60c20c |
| Snorkel/weak_labels.csv | 246b9506de58d14ad15328ff5225b80334ec30e76a1f1a3f771d1622b9f306ff | 3cc5c0fca92a7c0d92bcab609d19759fb6dbe945f640bea9cf82752faa0537fe |

</details>
