# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 100 |
| 投票变化样本 | 546 | 13 |
| LF 覆盖 | 2544 → 2655 | 63 → 67 |
| LF 新增 / 丢失覆盖 | 111 / 0 | 4 / 0 |
| 聚合输出 | 2543 → 2644 | 63 → 67 |
| 新增 / 丢失输出 | 112 / 11 | 4 / 0 |
| 预测变化样本 | 123 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 16 | 0 → 0 |
| 概率变化样本 | 127 | 4 |
| 最大概率差的均值 | 0.013637 | 0.020000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.00% | 67.00% |
| 全量 Macro-F1 | 84.96% | 86.73% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_casual_greeting | 107 | 5 |
| lf_ham_typo_relational | 228 | 7 |
| lf_ham_personal_future_plan | 238 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d43b89b697722f2d357268ebb14afee4f89ff9025fd8ba199683c797087db2f4 | 741a9f67bb91192eeca4f8c625cbb49a736c280482ca98bd0fbf3f1a46976afb |
| results/lf_votes.csv | 09fd5a6a271c5765f619628a048a2dbb78f789e3b9506c0843003a5a1d4f09af | 0d1ab470d15dc2d278695d4a5da1188ecfc69aaedd313212c12ed67eed769f0d |
| simple_vote/weak_labels.csv | ab8eb5566d265dad231bf0c62e0477393fa0269c6752f4281babac3275efc6d7 | bed2acd73b964e20c4ab656dbb473e16fb70c4632f69065c5ade53daf581413a |

</details>
