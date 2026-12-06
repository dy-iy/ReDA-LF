# v5 → v6 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 429 | 48 |
| LF 覆盖 | 3339 → 3460 | 381 → 396 |
| LF 新增 / 丢失覆盖 | 121 / 0 | 15 / 0 |
| 聚合输出 | 3334 → 3455 | 381 → 396 |
| 新增 / 丢失输出 | 121 / 0 | 15 / 0 |
| 预测变化样本 | 121 | 15 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 26 | 1 → 1 |
| 概率变化样本 | 129 | 15 |
| 最大概率差的均值 | 0.013629 | 0.015000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 75.80% | 78.80% |
| 全量 Macro-F1 | 89.50% | 91.66% |

验证集：修复 15 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 1073720e3a61de5dcd06785658409e5c0656b6eda7c820095a57e693b6675d8a | 68c65880cf88c2e23ef2bcc6fe90a52a34ea2bff426097c4cea46d6ccb76bf02 |
| results/lf_votes.csv | e649bb66eda4e0b0b814519c98729faffa98bea10008ee379935bf77b8eeaaa2 | 02bea5f0631cbb65e6810af2449cb60b936ed8d42f37851a4da4960a9d51badb |
| simple_vote/weak_labels.csv | b52862ee51e05607b016ee505d29c035753bbad8605d9d8da6c8036cdb3e3359 | 9489c836b458ab67e4c1eb39bfe071d3e437e7383973aaab25ef1c94551e2bf8 |

</details>
