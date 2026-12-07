# v2 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5408 | 684 |
| LF 覆盖 | 7612 → 9851 | 950 → 1221 |
| LF 新增 / 丢失覆盖 | 2239 / 0 | 271 / 0 |
| 聚合输出 | 7464 → 9573 | 928 → 1188 |
| 新增 / 丢失输出 | 2224 / 115 | 275 / 15 |
| 预测变化样本 | 2348 | 290 |
| 类别翻转 | 9 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 234 → 527 | 39 → 70 |
| 概率变化样本 | 2480 | 311 |
| 最大概率差的均值 | 0.059312 | 0.058413 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.40% | 42.20% |
| 全量 Macro-F1 | 48.26% | 56.91% |

验证集：修复 226 · 退化 6 · 新增误标 49


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_quality_praise_guard | 1976 | 246 |
| lf_neg_hyperbolic_dismissal | 1859 | 233 |
| lf_neg_boredom_dull_lexicon | 1483 | 202 |
| lf_pos_rewatch_endorse_phrase | 309 | 35 |
| lf_pos_net_tail_positive | 928 | 106 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 63c05cf6b49d8e890f0f73883612e6869599c47bd7f34100eeca3f8916c817b0 | 61bd976e2147fda9306741b1a2df9abf69b7549869e1e0568383e9f320739e0c |
| results/lf_votes.csv | 6d44c2ea26abe13c8dfd2636d9b6cdad198dc333f4cd235634198cb523c12c35 | 36e0be492a748bee35ccdbfd4e1d201f0130e9b9727bad34cb3d34f4d554f793 |
| simple_vote/weak_labels.csv | 6b5c9677c3669ed40c35f758860d595390b17bd45a026e81369e589b6b6cf4c9 | cb611a34007aea9e8f5ff6802f2906ea9f3cfbe74907194b118d9e29c281d20f |

</details>
