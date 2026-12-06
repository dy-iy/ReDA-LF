# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 15457 | 1969 |
| LF 覆盖 | 14802 → 21446 | 1961 → 2745 |
| LF 新增 / 丢失覆盖 | 6644 / 0 | 784 / 0 |
| 聚合输出 | 14802 → 21446 | 1961 → 2745 |
| 新增 / 丢失输出 | 6644 / 0 | 784 / 0 |
| 预测变化样本 | 7946 | 965 |
| 类别翻转 | 1302 | 181 |
| 投票未变但聚合预测变化 | 101 | 10 |
| LF 冲突 | 683 → 2152 | 71 → 284 |
| 概率变化样本 | 21446 | 2745 |
| 最大概率差的均值 | 0.175872 | 0.172766 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.50% | 63.11% |
| 全量 Macro-F1 | 59.59% | 73.25% |

验证集：修复 757 · 退化 88 · 新增误标 208


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_general | 5338 | 756 |
| lf_negative_general | 8101 | 965 |
| lf_negative_service_general | 3009 | 364 |
| lf_negative_value | 2721 | 334 |
| lf_negative_return_general | 2665 | 338 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 188ecb7eb2651fa612476bf9175372b9eb2dd2b56a58c3770de1d954c40e25ef | 668c6eecbd2236baa17ce18232608478efb9878ce92810a66a30b852486f5a7e |
| results/lf_votes.csv | d2e6ca525ce70bfb81a78db8684d77921371d90b22dd77f2f936ca08402854c5 | b595dbdf3539d34cd3a0c833fd1a4036e7b5d19abf2e7be81bc3b0c2b16f091b |
| Snorkel/weak_labels.csv | 4fd1760901b208b00e06a917815501c5fe9a95d540a8cf8a1e3bff725f5673a6 | 74c62796d1cf0b417556327e57e514a291690e5490395d8f7d6c07cee51d0b49 |

</details>
