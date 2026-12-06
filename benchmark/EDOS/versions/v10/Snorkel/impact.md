# v9 → v10 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 720 | 114 |
| LF 覆盖 | 6073 → 6521 | 880 → 942 |
| LF 新增 / 丢失覆盖 | 470 / 22 | 68 / 6 |
| 聚合输出 | 6073 → 6521 | 880 → 942 |
| 新增 / 丢失输出 | 470 / 22 | 68 / 6 |
| 预测变化样本 | 525 | 78 |
| 类别翻转 | 33 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 58 → 70 | 8 → 9 |
| 概率变化样本 | 3873 | 560 |
| 最大概率差的均值 | 0.013969 | 0.015109 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.10% | 36.60% |
| 全量 Macro-F1 | 43.47% | 45.48% |

验证集：修复 57 · 退化 7 · 新增误标 15


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_no_female_reference | 25 | 5 |
| lf_not_sexist_casual_gender_chat | 5 | 3 |
| lf_not_sexist_attraction_banter | 614 | 90 |
| lf_sexist_promiscuity_shame | 42 | 9 |
| lf_sexist_universal_women_negative | 39 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7efd6d1f5bbf94ffcd4fc16e7d571f50979ea0dbc20c35e290314ff40e035715 | 8cd6e28ede60b08e93752867bed9ecf1741a40394a4d4759feb0a5f083cfe9ec |
| results/lf_votes.csv | f916dd614245280edfb1ee8f22163684197a3e47e99cbe0ce63c353ce38f5468 | 12849bca66ed4f7438157536ed902aebf6d26aee6a74c3e97e380bb69a828402 |
| Snorkel/weak_labels.csv | 17ee3c7af1c8602e015edc24be20925eb18e885b5041d410464825fef3346757 | 3e3ba734ff0f941547cd6ce5529c3b31b58ac351b7861f09032d4f3f4fc367c7 |

</details>
