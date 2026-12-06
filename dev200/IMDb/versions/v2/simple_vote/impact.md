# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 200 |
| 投票变化样本 | 7865 | 80 |
| LF 覆盖 | 2815 → 8891 | 39 → 97 |
| LF 新增 / 丢失覆盖 | 6076 / 0 | 58 / 0 |
| 聚合输出 | 2771 → 8752 | 37 → 94 |
| 新增 / 丢失输出 | 6045 / 64 | 57 / 0 |
| 预测变化样本 | 6123 | 58 |
| 类别翻转 | 14 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 210 | 2 → 4 |
| 概率变化样本 | 6148 | 58 |
| 最大概率差的均值 | 0.153068 | 0.145833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 17.00% | 41.50% |
| 全量 Macro-F1 | 28.67% | 56.21% |

验证集：修复 50 · 退化 1 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_netpolarity_tail | 4752 | 43 |
| lf_neg_netpolarity_tail | 1523 | 19 |
| lf_contrast_last_clause | 1919 | 18 |
| lf_neg_skip_verdict | 614 | 10 |
| lf_pos_strong_endorse | 1414 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 61116154dfe6f70eb627703951d6f99e68a4c35bc4f4a83d0b95b7829dea7ac0 | be24200109f2ef35db3d7877b043105d1c2204c05f78a22161eef48b30e8145f |
| results/lf_votes.csv | 9d87678e5ed6f044e8c7a2e74877d2cfae409b10dcd40dee2d583709a8355613 | 3cc1432e15135ef1880d546df3766d6ceb57297ec9dafb11942a8616c0ab76cc |
| simple_vote/weak_labels.csv | 01055a179eccb515de01257910221d4b768989e81a45a8f2a82070e47a22b355 | 24ef81985984bd444e4ee37100471eb1624667ebc3def6d78de0c80a330c8a2a |

</details>
