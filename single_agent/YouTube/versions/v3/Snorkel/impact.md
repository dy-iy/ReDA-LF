# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 199 | 26 |
| LF 覆盖 | 1179 → 1286 | 103 → 117 |
| LF 新增 / 丢失覆盖 | 110 / 3 | 14 / 0 |
| 聚合输出 | 1179 → 1286 | 103 → 117 |
| 新增 / 丢失输出 | 110 / 3 | 14 / 0 |
| 预测变化样本 | 133 | 18 |
| 类别翻转 | 20 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 6 | 0 → 0 |
| 概率变化样本 | 1158 | 99 |
| 最大概率差的均值 | 0.054081 | 0.093085 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.67% | 96.67% |
| 全量 Macro-F1 | 87.15% | 97.84% |

验证集：修复 18 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promotional_link | 58 | 8 |
| lf_video_opinion | 46 | 4 |
| lf_promo_call_to_action_spam | 91 | 12 |
| lf_short_harmless_ham | 9 | 1 |
| lf_general_public_sentiment_ham | 16 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 38b55f63daad13b6369d5061946a6a59bacaa8689fa6ba9661592e53d0600d84 | bcb213dafbea4aefd8c19a872203e7cf03a0dd28b28a860929d484df62436ad9 |
| results/lf_votes.csv | 6436c5e8e5292c1e07215ed30fd38d98155036ba6e8810fee925a4a9ecdbdb22 | 26300cb5c794879dfbba5d418892154332a4b141e74ae46e04421f2186faa452 |
| Snorkel/weak_labels.csv | 650e5c89f64da334e63d6da184782926534975ec9243c82fa36388f50319b61a | 55abffbb70ea8e6fec48071fd475e2944a7af140ed9f641aac4d3506aa950093 |

</details>
