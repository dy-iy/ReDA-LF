# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 50 |
| 投票变化样本 | 13654 | 16 |
| LF 覆盖 | 40804 → 46285 | 31 → 37 |
| LF 新增 / 丢失覆盖 | 6161 / 680 | 7 / 1 |
| 聚合输出 | 39584 → 44969 | 31 → 37 |
| 新增 / 丢失输出 | 6483 / 1098 | 7 / 1 |
| 预测变化样本 | 7637 | 8 |
| 类别翻转 | 56 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1503 → 2066 | 0 → 0 |
| 概率变化样本 | 7810 | 8 |
| 最大概率差的均值 | 0.057095 | 0.120000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.00% | 70.00% |
| 全量 Macro-F1 | 70.92% | 78.63% |

验证集：修复 6 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_results | 9710 | 9 |
| lf_business_deals_regulation_lexicon | 2517 | 4 |
| lf_business_corporate_filing_structural | 2553 | 3 |
| lf_sports_offfield_transactions_structural | 347 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a6d86b41789452d7a9489207d57520ef62d8da2563fa91ee3c896bf36141dbc8 | 451b80eb689b7f1e5a22466138bd9477b06837ba4a58163efdf1770a3bffdaa7 |
| results/lf_votes.csv | 33f0646528d626135526045d859e3860d5e1f44d26d293cf366b74bd2fa497ce | e16aed8486558578fbb5b3c4b5663c309e09e493df4563e3b5a63e78a3aa6382 |
| simple_vote/weak_labels.csv | 6421f713c20fdb771652b13bb13ae442b305c4bb431a13e1aee229f66ed25b58 | e51ec7f1220d430b8002b2bf45d25fe8ee64b2bf4eb741539f28267ee42c85bb |

</details>
