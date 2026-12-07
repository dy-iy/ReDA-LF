# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 610 | 72 |
| LF 覆盖 | 1336 → 1619 | 147 → 186 |
| LF 新增 / 丢失覆盖 | 283 / 0 | 39 / 0 |
| 聚合输出 | 1331 → 1613 | 146 → 185 |
| 新增 / 丢失输出 | 283 / 1 | 39 / 0 |
| 预测变化样本 | 284 | 39 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 7 | 1 → 1 |
| 概率变化样本 | 285 | 39 |
| 最大概率差的均值 | 0.031138 | 0.039000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 29.20% | 37.00% |
| 全量 Macro-F1 | 61.90% | 68.87% |

验证集：修复 39 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_multi_question_personal | 202 | 24 |
| lf_spam_url_promo | 66 | 6 |
| lf_ham_apology_personal | 108 | 15 |
| lf_spam_shortcode_charge | 202 | 25 |
| lf_ham_affection_net | 81 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e17c18d68f93b1299a9ae3002809ae80d45faa000e69846c4215f98f8a32b583 | c2cd40d717f1e9866dea1d323fa7b6193c384d24fedf3496827a394bc76fde45 |
| results/lf_votes.csv | 5a83f8b13876931bc2795baba5836cd6744b412f66fe8fdfff9b4f35f0896d2f | eac9f0a5348010852df8e1a74b300cedc18aadd92c22171f84df2ea92f1ce492 |
| simple_vote/weak_labels.csv | f25169a1969d8540a98d9cb2571e9f590b1af65314a6f066ddbb89367a7df4af | d4c6c5757ec2a0d8c4ca390311ad89243cb4d360b25bfd2d7874b97dce7403dc |

</details>
