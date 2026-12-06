# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 50 |
| 投票变化样本 | 16838 | 28 |
| LF 覆盖 | 12582 → 19538 | 21 → 34 |
| LF 新增 / 丢失覆盖 | 7047 / 91 | 13 / 0 |
| 聚合输出 | 12582 → 19538 | 21 → 34 |
| 新增 / 丢失输出 | 7047 / 91 | 13 / 0 |
| 预测变化样本 | 7540 | 13 |
| 类别翻转 | 402 | 0 |
| 投票未变但聚合预测变化 | 7 | 0 |
| LF 冲突 | 495 → 1531 | 2 → 0 |
| 概率变化样本 | 15939 | 29 |
| 最大概率差的均值 | 0.130294 | 0.142521 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.00% | 64.00% |
| 全量 Macro-F1 | 55.82% | 75.91% |

验证集：修复 12 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_exclaim_enthusiasm | 339 | 2 |
| lf_neg_complaint_escalation | 5304 | 10 |
| lf_pos_warm_experience_lb | 10459 | 15 |
| lf_pos_recommend_revisit | 2937 | 9 |
| lf_neg_tail_verdict_lb | 2041 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 1692c1f5149375e02249c152325c79b357b8843fa30a6bfb6c44062cee5fef63 | cf987b5ed73c55f8978664d4fbc2c47adc02e659e97b02790747f563b0664bb6 |
| results/lf_votes.csv | 0fecc1a493b4333cd0d5fdd5d42fcfddefacc58f94d5f311c7b714671b8e7f00 | 133cfe0c0498aa682894a14f69b8976b9824fd868320bc6cd351d963604294c0 |
| Snorkel/weak_labels.csv | 9c3cecc2ecff56dbdb4eecc4d493cd7e3dcaef0c03983ca35d252cea3f94bcc2 | ed13c91c6b228facf6af19bdcf14d9c52bc1dbe5168b815d3dd656a6d0cddb19 |

</details>
