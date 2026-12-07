# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 7490 | 997 |
| LF 覆盖 | 14396 → 16985 | 1902 → 2233 |
| LF 新增 / 丢失覆盖 | 2665 / 76 | 340 / 9 |
| 聚合输出 | 14112 → 16434 | 1868 → 2169 |
| 新增 / 丢失输出 | 2798 / 476 | 355 / 54 |
| 预测变化样本 | 3415 | 423 |
| 类别翻转 | 141 | 14 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 442 → 1028 | 53 → 110 |
| 概率变化样本 | 3664 | 453 |
| 最大概率差的均值 | 0.058745 | 0.057868 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.32% | 52.58% |
| 全量 Macro-F1 | 57.55% | 66.34% |

验证集：修复 339 · 退化 25 · 新增误标 30


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_overall_tail_balance | 286 | 39 |
| lf_neg_decline_comparison | 2311 | 277 |
| lf_pos_short_praise_balance | 2441 | 368 |
| lf_neg_consumer_directive | 1963 | 241 |
| lf_neg_mild_quality_balance | 1615 | 220 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e886121d187ef72518a38fa0266aa290f29be4b7f1e4307eaa7086a2ef1cde73 | 573795329fe45024a05439bf306a5425926d40e44d86cc2fb3910b59e17d7e2a |
| results/lf_votes.csv | f00e43ddbbec801a8c750244e773258b6fb7058c72d2de5551af99665713f613 | 7137c56bde8567a390cdd6aa8585c6d9194fe347c1089b41a128defd5d8af1c6 |
| simple_vote/weak_labels.csv | d8b717c0f1511777d1295d6035824d4e987acb1b13d516578fb700e1f766bfae | 1ae61f7e307565408b8d141fdfc84d4be97141175f9115bc1a523f1e1613bcf4 |

</details>
