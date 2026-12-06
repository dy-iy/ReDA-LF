# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 538 | 25 |
| LF 覆盖 | 1286 → 1407 | 117 → 118 |
| LF 新增 / 丢失覆盖 | 121 / 0 | 1 / 0 |
| 聚合输出 | 1286 → 1407 | 117 → 118 |
| 新增 / 丢失输出 | 121 / 0 | 1 / 0 |
| 预测变化样本 | 122 | 1 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 9 | 0 → 0 |
| 概率变化样本 | 1242 | 97 |
| 最大概率差的均值 | 0.052441 | 0.028588 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 96.67% | 97.50% |
| 全量 Macro-F1 | 97.84% | 98.24% |

验证集：修复 1 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sub4sub_selfpromo_spam | 252 | 18 |
| lf_metric_milestone_discussion_ham | 135 | 2 |
| lf_question_discussion_ham | 164 | 5 |
| lf_year_nostalgia_ham | 30 | 1 |
| lf_social_follow_spam | 21 | 0 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bcb213dafbea4aefd8c19a872203e7cf03a0dd28b28a860929d484df62436ad9 | 3dda802f387baef26be0a0f03549b7cd97fd24fe74b3cad7c14d579f4022386e |
| results/lf_votes.csv | 26300cb5c794879dfbba5d418892154332a4b141e74ae46e04421f2186faa452 | 49c2ff820f8240e0e0d1c159ac6fb2ae448ca52f2fede98c10d1507018720715 |
| Snorkel/weak_labels.csv | 55abffbb70ea8e6fec48071fd475e2944a7af140ed9f641aac4d3506aa950093 | 6b15ddb4d5d29501e7532abf2c088e9ba1e262dd951b08cc6e739aaf840248e0 |

</details>
