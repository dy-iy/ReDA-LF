# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1248 | 136 |
| LF 覆盖 | 266 → 1336 | 30 → 147 |
| LF 新增 / 丢失覆盖 | 1070 / 0 | 117 / 0 |
| 聚合输出 | 266 → 1336 | 30 → 147 |
| 新增 / 丢失输出 | 1070 / 0 | 117 / 0 |
| 预测变化样本 | 1239 | 135 |
| 类别翻转 | 169 | 18 |
| 投票未变但聚合预测变化 | 27 | 1 |
| LF 冲突 | 0 → 5 | 0 → 1 |
| 概率变化样本 | 1336 | 147 |
| 最大概率差的均值 | 0.063374 | 0.063970 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.40% | 23.80% |
| 全量 Macro-F1 | 2.58% | 42.87% |

验证集：修复 107 · 退化 0 · 新增误标 28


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
| Snorkel/metrics.json | d43943492cd0a62aabf25388e485fc229b3e4a3c96e84f3c3d35cd7dfe3fceab | dd571b8edb6fdc163229a3855055fb3118860f99562a18a1885d6c965709cd6d |
| results/lf_votes.csv | 4419c3ace81edd693fd8a1a9be4e312190e756a7cfdc116d3d2c14eaf433655e | 5a83f8b13876931bc2795baba5836cd6744b412f66fe8fdfff9b4f35f0896d2f |
| Snorkel/weak_labels.csv | b20323553287591a5f20eb6a671d224da4ff0fa8847cad5c404f94caa3d22880 | f2d3d681e95daeed22e5951d3a293251380813e3e33b2a378bdc9e34f35f2853 |

</details>
