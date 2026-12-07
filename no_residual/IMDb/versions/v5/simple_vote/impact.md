# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 1988 | 279 |
| LF 覆盖 | 9851 → 9990 | 1221 → 1242 |
| LF 新增 / 丢失覆盖 | 254 / 115 | 38 / 17 |
| 聚合输出 | 9573 → 9749 | 1188 → 1211 |
| 新增 / 丢失输出 | 347 / 171 | 46 / 23 |
| 预测变化样本 | 525 | 69 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 527 → 433 | 70 → 60 |
| 概率变化样本 | 640 | 88 |
| 最大概率差的均值 | 0.013754 | 0.015060 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.20% | 43.48% |
| 全量 Macro-F1 | 56.91% | 58.30% |

验证集：修复 42 · 退化 10 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 53 | 8 |
| lf_neg_boredom_dull_lexicon | 484 | 61 |
| lf_neg_craft_critique_balance | 849 | 133 |
| lf_pos_worthwhile_endorse_balance | 647 | 83 |
| lf_pos_emotional_endorse_pattern | 95 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 61bd976e2147fda9306741b1a2df9abf69b7549869e1e0568383e9f320739e0c | 4f9d10968d4a5ad577887eab2399e708b20eacfe507d6d032e3b55f1703cec90 |
| results/lf_votes.csv | 36e0be492a748bee35ccdbfd4e1d201f0130e9b9727bad34cb3d34f4d554f793 | c99b6c3b832fd32408d33ad76063e2ddd6820de2e20127c863464fd3f2e774b1 |
| simple_vote/weak_labels.csv | cb611a34007aea9e8f5ff6802f2906ea9f3cfbe74907194b118d9e29c281d20f | 10a04c4fbc194d4c89feaa99d5c94da7b6981aa5f285de69b8afece86d3bca27 |

</details>
