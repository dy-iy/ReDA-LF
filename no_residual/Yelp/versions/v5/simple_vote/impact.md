# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10159 | 1301 |
| LF 覆盖 | 18193 → 19680 | 2383 → 2558 |
| LF 新增 / 丢失覆盖 | 1499 / 12 | 179 / 4 |
| 聚合输出 | 17636 → 18940 | 2321 → 2478 |
| 新增 / 丢失输出 | 1734 / 430 | 217 / 60 |
| 预测变化样本 | 2166 | 277 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1249 → 1922 | 139 → 228 |
| 概率变化样本 | 2892 | 361 |
| 最大概率差的均值 | 0.036499 | 0.036187 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 55.97% | 58.95% |
| 全量 Macro-F1 | 68.73% | 70.28% |

验证集：修复 156 · 退化 43 · 新增误标 61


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
| simple_vote/metrics.json | 240ab30833871bb2b209eeeff5bd9636a2a017f5f5fabd262313a2c54db9a279 | 3c9eea4f2e6c43d0a115397757a22162afa3a7c6d5393014008d3b2faa82810f |
| results/lf_votes.csv | 9f93bf0305892c044f6973854f7a709ab0d08964b7926c8bdb1f6a8edbbeeb2f | 68939880d268f0a17a75187f854993a92f3b0f644ecad46e47b0c6aaa6eae798 |
| simple_vote/weak_labels.csv | 4c632fa3b284cac4da9dbfda9d10552c667dfc681d99a9a0a5c61dd44e005100 | f104db2169f835282aa852ba226834dc4996814da650b7bf0fe0156d98057acb |

</details>
