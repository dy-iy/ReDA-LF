# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 50 |
| 投票变化样本 | 657 | 13 |
| LF 覆盖 | 2173 → 2502 | 27 → 36 |
| LF 新增 / 丢失覆盖 | 329 / 0 | 9 / 0 |
| 聚合输出 | 2173 → 2502 | 27 → 36 |
| 新增 / 丢失输出 | 329 / 0 | 9 / 0 |
| 预测变化样本 | 545 | 13 |
| 类别翻转 | 216 | 4 |
| 投票未变但聚合预测变化 | 216 | 4 |
| LF 冲突 | 10 → 13 | 0 → 0 |
| 概率变化样本 | 925 | 18 |
| 最大概率差的均值 | 0.008716 | 0.020499 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 46.00% | 72.00% |
| 全量 Macro-F1 | 55.43% | 90.54% |

验证集：修复 13 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_short_informal | 585 | 9 |
| lf_ham_first_person_plan | 105 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8eb8f6a8b908ca2cbc436a5a9e82ca4cbff6151dba32d64b1d9492c5637e8c9a | 355a58b8d17fb76aece6c9b3cc2ce1bb54f8b21e67d141f1b16de22e71331e53 |
| results/lf_votes.csv | e31af070968c6b3be9a456e79198fdb6174c820f7bb70bce390a1f990d15cfa0 | 30efdedc406bfa1e21cb1621406d9da401ab77813c4d0d838cb892856c276ce8 |
| Snorkel/weak_labels.csv | 43d3d3326f8c365efe74eda38c2e310a59cd1ec7ebe0bc9f22a180973dc4eddd | 3ab32d8cff9af27c81137c4d2e600d36524b17370f2b46e5ba5a4b33c6476f84 |

</details>
