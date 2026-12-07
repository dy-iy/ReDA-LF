# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10159 | 1301 |
| LF 覆盖 | 18193 → 19680 | 2383 → 2558 |
| LF 新增 / 丢失覆盖 | 1499 / 12 | 179 / 4 |
| 聚合输出 | 18193 → 19680 | 2383 → 2558 |
| 新增 / 丢失输出 | 1499 / 12 | 179 / 4 |
| 预测变化样本 | 2159 | 260 |
| 类别翻转 | 648 | 77 |
| 投票未变但聚合预测变化 | 9 | 1 |
| LF 冲突 | 1249 → 1922 | 139 → 228 |
| 概率变化样本 | 11387 | 1397 |
| 最大概率差的均值 | 0.046516 | 0.044626 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.82% | 57.84% |
| 全量 Macro-F1 | 67.68% | 67.75% |

验证集：修复 143 · 退化 66 · 新增误标 113


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_service | 171 | 18 |
| lf_neg_slow_wait_service_balance | 796 | 100 |
| lf_neg_hygiene_filth_balance | 372 | 37 |
| lf_neg_final_verdict_never_again | 1201 | 139 |
| lf_pos_consistent_praise_balance | 8077 | 1055 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | aa605c2a658e4ac8dfafaebee922b797ebb366c2ee072ebfb6b921154a4141be | ac6f68895353ddfa40298d1e5ca2586d7fa9c673cd79886854d0b3d389fc552c |
| results/lf_votes.csv | 9f93bf0305892c044f6973854f7a709ab0d08964b7926c8bdb1f6a8edbbeeb2f | 68939880d268f0a17a75187f854993a92f3b0f644ecad46e47b0c6aaa6eae798 |
| Snorkel/weak_labels.csv | 7f370fae65d596d3fd8074fada33bd0822b3b8e9c9340c8df51714e1aeb8f749 | 9e0cf6dc49ea1b9470d695a28cc69e91f96d774b8b51209b54807cae03362ddf |

</details>
