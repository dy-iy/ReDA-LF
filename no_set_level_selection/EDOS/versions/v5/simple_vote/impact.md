# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1749 | 269 |
| LF 覆盖 | 2661 → 4154 | 394 → 609 |
| LF 新增 / 丢失覆盖 | 1493 / 0 | 218 / 3 |
| 聚合输出 | 2639 → 4112 | 392 → 600 |
| 新增 / 丢失输出 | 1492 / 19 | 218 / 10 |
| 预测变化样本 | 1511 | 228 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 25 → 54 | 3 → 11 |
| 概率变化样本 | 1518 | 230 |
| 最大概率差的均值 | 0.054083 | 0.057208 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 17.85% | 26.70% |
| 全量 Macro-F1 | 30.49% | 39.73% |

验证集：修复 183 · 退化 6 · 新增误标 35


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_hostile_direct_slur | 297 | 41 |
| lf_not_sexist_short_neutral_reply | 1371 | 208 |
| lf_sexist_collective_devaluation | 84 | 18 |
| lf_not_sexist_url_report | 0 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 062f8f9d106cb1aee14ac64eb7d329f8a965555ffdcda6d3b396a7b0b6f45b42 | a5c48d75ceb203f92ac6c297fcec350adafd02e6bf217cf28a7191cbee58d805 |
| results/lf_votes.csv | 518e7dafd5c60d8055c9ee13e53e75c4939f0af52e6db996dd8ed624f1d26ee0 | fe40eb5d1cb087f3190d62fb1fe7eb190ce909c383449b160e85341027abaf86 |
| simple_vote/weak_labels.csv | 83fd2a15399923e90d90933e8b87f81d8ade511ec1f60b2ec7707f66ffc71fbc | 59eb6daf27101c627d53996f1913a2b31f2bfab4dc3913a3446ca83bbe2f67d2 |

</details>
