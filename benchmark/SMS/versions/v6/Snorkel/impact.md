# v5 → v6 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 429 | 48 |
| LF 覆盖 | 3339 → 3460 | 381 → 396 |
| LF 新增 / 丢失覆盖 | 121 / 0 | 15 / 0 |
| 聚合输出 | 3339 → 3460 | 381 → 396 |
| 新增 / 丢失输出 | 121 / 0 | 15 / 0 |
| 预测变化样本 | 126 | 16 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 26 | 1 → 1 |
| 概率变化样本 | 810 | 97 |
| 最大概率差的均值 | 0.004981 | 0.007475 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 75.60% | 78.40% |
| 全量 Macro-F1 | 89.01% | 90.74% |

验证集：修复 15 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_adult_premium_call_spam | 22 | 2 |
| lf_ringtone_reply_spam | 41 | 6 |
| lf_placeholder_number_ham | 172 | 19 |
| lf_forwarded_joke_ham | 71 | 9 |
| lf_casual_agreement_balance_ham | 134 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3ce55070445dcbdee948ab6c5f93c67590d4644d86e194d37969a14cc6548c92 | 7b55e62dc88d6af15a180e03f417761e38be2577ec559eff0cecb7ab7628998f |
| results/lf_votes.csv | e649bb66eda4e0b0b814519c98729faffa98bea10008ee379935bf77b8eeaaa2 | 02bea5f0631cbb65e6810af2449cb60b936ed8d42f37851a4da4960a9d51badb |
| Snorkel/weak_labels.csv | 67ec58bba8daafa414045f1a671b044aec0b74f0d1d14898c07be1708d7fee78 | 89c10890a2e05dc2754f3a2ed57311338ca1c9822a2c9c07fc205e184b84e8be |

</details>
