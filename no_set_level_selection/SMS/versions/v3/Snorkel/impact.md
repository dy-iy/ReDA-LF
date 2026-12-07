# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 610 | 72 |
| LF 覆盖 | 1336 → 1619 | 147 → 186 |
| LF 新增 / 丢失覆盖 | 283 / 0 | 39 / 0 |
| 聚合输出 | 1336 → 1619 | 147 → 186 |
| 新增 / 丢失输出 | 283 / 0 | 39 / 0 |
| 预测变化样本 | 569 | 67 |
| 类别翻转 | 286 | 28 |
| 投票未变但聚合预测变化 | 159 | 15 |
| LF 冲突 | 5 → 7 | 1 → 1 |
| 概率变化样本 | 1570 | 182 |
| 最大概率差的均值 | 0.039665 | 0.039500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 23.80% | 37.20% |
| 全量 Macro-F1 | 42.87% | 69.00% |

验证集：修复 67 · 退化 0 · 新增误标 0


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
| Snorkel/metrics.json | dd571b8edb6fdc163229a3855055fb3118860f99562a18a1885d6c965709cd6d | e0aa4844af495aa9589a68c08541987e9050412162fceda788f3422a4dbef65b |
| results/lf_votes.csv | 5a83f8b13876931bc2795baba5836cd6744b412f66fe8fdfff9b4f35f0896d2f | eac9f0a5348010852df8e1a74b300cedc18aadd92c22171f84df2ea92f1ce492 |
| Snorkel/weak_labels.csv | f2d3d681e95daeed22e5951d3a293251380813e3e33b2a378bdc9e34f35f2853 | bdbb6be0a95200381c8be99f420520686512ae1a7a78afb2de050d4d6f61a512 |

</details>
