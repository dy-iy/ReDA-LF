# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 200 |
| 投票变化样本 | 6874 | 57 |
| LF 覆盖 | 20862 → 21095 | 143 → 146 |
| LF 新增 / 丢失覆盖 | 385 / 152 | 6 / 3 |
| 聚合输出 | 20153 → 20400 | 139 → 143 |
| 新增 / 丢失输出 | 555 / 308 | 7 / 3 |
| 预测变化样本 | 872 | 10 |
| 类别翻转 | 9 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1008 → 1184 | 5 → 6 |
| 概率变化样本 | 1042 | 11 |
| 最大概率差的均值 | 0.013616 | 0.024333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.50% | 66.50% |
| 全量 Macro-F1 | 74.63% | 77.34% |

验证集：修复 6 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_product | 536 | 4 |
| lf_pos_praise_lexicon | 168 | 3 |
| lf_neg_service_denial_pattern | 1954 | 16 |
| lf_pos_enthusiasm_density | 4539 | 39 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 7e10d2aafacfd93b495eb1b0a5fa28fad36b45db59822eca50e2c80afa3e5af7 | eba6437574e22098bc14ef884a7e70275c0438c40d198c19b5d4dc2d37412bcd |
| results/lf_votes.csv | a6a4c78a91814131e9588ea26193ee833fc0e50c7611fd4d5a25df9fbfd08437 | 228ffc72f8952904fe867f6ca2c71a327c4801383826f7b7d582396f0a5127a8 |
| simple_vote/weak_labels.csv | f09b1b478f6cc95c4af1b63724e7375a874572129ed26676656748da396eab59 | 46bd81ba7dfa6182131c20d0b3be6555cce1725df361e34ce532c0dca4255013 |

</details>
