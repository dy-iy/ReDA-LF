# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1248 | 136 |
| LF 覆盖 | 266 → 1336 | 30 → 147 |
| LF 新增 / 丢失覆盖 | 1070 / 0 | 117 / 0 |
| 聚合输出 | 266 → 1331 | 30 → 146 |
| 新增 / 丢失输出 | 1069 / 4 | 117 / 1 |
| 预测变化样本 | 1073 | 118 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 5 | 0 → 1 |
| 概率变化样本 | 1073 | 118 |
| 最大概率差的均值 | 0.117370 | 0.118000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.80% | 29.20% |
| 全量 Macro-F1 | 24.15% | 61.90% |

验证集：修复 117 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_numeric_push | 458 | 49 |
| lf_ham_personal_chat | 507 | 59 |
| lf_ham_plan_question | 280 | 26 |
| lf_spam_premium_reply | 40 | 5 |
| lf_ham_ack_ping | 28 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 391fb2b0b31a4ee25cce7348b575181225d6f798a7a8db9a473b78ca85902022 | e17c18d68f93b1299a9ae3002809ae80d45faa000e69846c4215f98f8a32b583 |
| results/lf_votes.csv | 4419c3ace81edd693fd8a1a9be4e312190e756a7cfdc116d3d2c14eaf433655e | 5a83f8b13876931bc2795baba5836cd6744b412f66fe8fdfff9b4f35f0896d2f |
| simple_vote/weak_labels.csv | 7602264fb0a99930305d752fb5d0e547590bd4aed18f22fc3a519a425b605a7b | f25169a1969d8540a98d9cb2571e9f590b1af65314a6f066ddbb89367a7df4af |

</details>
