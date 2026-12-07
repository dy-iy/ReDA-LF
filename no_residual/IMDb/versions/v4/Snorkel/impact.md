# v2 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5408 | 684 |
| LF 覆盖 | 7612 → 9851 | 950 → 1221 |
| LF 新增 / 丢失覆盖 | 2239 / 0 | 271 / 0 |
| 聚合输出 | 7612 → 9851 | 950 → 1221 |
| 新增 / 丢失输出 | 2239 / 0 | 271 / 0 |
| 预测变化样本 | 2353 | 286 |
| 类别翻转 | 114 | 15 |
| 投票未变但聚合预测变化 | 2 | 1 |
| LF 冲突 | 234 → 527 | 39 → 70 |
| 概率变化样本 | 8056 | 983 |
| 最大概率差的均值 | 0.069757 | 0.068079 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.12% | 43.00% |
| 全量 Macro-F1 | 48.89% | 57.37% |

验证集：修复 229 · 退化 7 · 新增误标 57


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
| Snorkel/metrics.json | fe6e58828d5fdb27766e74a9b9a1052a0a1eb3ccaf51a7013197833f337347c4 | 4ce652325b65c2f6bd4396f088b7ce2eb543af102b58ae6391b0670f7eef1adb |
| results/lf_votes.csv | 6d44c2ea26abe13c8dfd2636d9b6cdad198dc333f4cd235634198cb523c12c35 | 36e0be492a748bee35ccdbfd4e1d201f0130e9b9727bad34cb3d34f4d554f793 |
| Snorkel/weak_labels.csv | 49d2202bece6a55d9de6106af7ea855935b4f0ac3d5e67eb2394aaa94d276c51 | 20f9881d5933de0c46c21d1901fc4fef3d965506d54d091a06d649829bcbea6a |

</details>
