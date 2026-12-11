# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 556 | 57 |
| LF 覆盖 | 2042 → 2161 | 214 → 230 |
| LF 新增 / 丢失覆盖 | 173 / 54 | 19 / 3 |
| 聚合输出 | 2042 → 2161 | 214 → 230 |
| 新增 / 丢失输出 | 173 / 54 | 19 / 3 |
| 预测变化样本 | 336 | 32 |
| 类别翻转 | 109 | 10 |
| 投票未变但聚合预测变化 | 56 | 6 |
| LF 冲突 | 82 → 50 | 8 → 5 |
| 概率变化样本 | 2211 | 233 |
| 最大概率差的均值 | 0.022941 | 0.021843 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 39.20% | 45.00% |
| 全量 Macro-F1 | 62.57% | 71.10% |

验证集：修复 29 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_personal_chat | 102 | 9 |
| lf_account_statement_scam | 11 | 3 |
| lf_ringtone_download_offer | 28 | 5 |
| lf_casual_plan_confirm | 316 | 34 |
| lf_placeholder_ham | 115 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 60f07814345f862fda07a29084beb059ed1d729c6cdbd6cf88d88c8c8c50c23c | 62e212aec1442a641ac366c8cb997f5d59880f5e3b336e60a73cdae552151ff1 |
| results/lf_votes.csv | 3f05cc42bb884dd17a228ad0a1adeaf0e059271e16e66f0d90682684281c2689 | ddf6c450d3eac7b1973d185bb85e0c2a4d511bafb7e49ddc2fedbd4e390ef76d |
| Snorkel/weak_labels.csv | e5069845c20c199a9659597399719c745a7f1b5513f66666453aafe07d67e3ab | d6bac7f85251aa30e2b3aa4d7210d6446526ab38f7be58aae254310e752600f9 |

</details>
