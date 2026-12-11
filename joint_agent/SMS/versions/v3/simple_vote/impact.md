# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 272 | 38 |
| LF 覆盖 | 1983 → 2042 | 203 → 214 |
| LF 新增 / 丢失覆盖 | 59 / 0 | 11 / 0 |
| 聚合输出 | 1927 → 1998 | 200 → 210 |
| 新增 / 丢失输出 | 96 / 25 | 14 / 4 |
| 预测变化样本 | 121 | 18 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 56 → 82 | 3 → 8 |
| 概率变化样本 | 122 | 19 |
| 最大概率差的均值 | 0.010610 | 0.016667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 40.60% |
| 全量 Macro-F1 | 60.22% | 67.65% |

验证集：修复 13 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_subscription_charge | 244 | 30 |
| lf_spam_urgent_cash_landline | 39 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 1437d4e1d55561c7b7cd4e315665dad23b11d83d330256afabba29f065e4a5d1 | 3deaa1d830f1eaaa66f867c89e71f2e5d15d59cc603c741e27149efdb01777d9 |
| results/lf_votes.csv | 98174a390aca2b8af2835859754b51351beece384047a6988358a083a36cd42e | 3f05cc42bb884dd17a228ad0a1adeaf0e059271e16e66f0d90682684281c2689 |
| simple_vote/weak_labels.csv | d1c19bba211fe522ad1e3f3a0bf69296fb6a09e366a9a563e4be9834f8957405 | 5edfd9b056456cd338090a7eee85a1d63d5b907e930fd7a180435993d2c463dc |

</details>
