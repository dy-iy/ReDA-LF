# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 1988 | 279 |
| LF 覆盖 | 9851 → 9990 | 1221 → 1242 |
| LF 新增 / 丢失覆盖 | 254 / 115 | 38 / 17 |
| 聚合输出 | 9851 → 9990 | 1221 → 1242 |
| 新增 / 丢失输出 | 254 / 115 | 38 / 17 |
| 预测变化样本 | 496 | 68 |
| 类别翻转 | 127 | 13 |
| 投票未变但聚合预测变化 | 2 | 1 |
| LF 冲突 | 527 → 433 | 70 → 60 |
| 概率变化样本 | 6438 | 774 |
| 最大概率差的均值 | 0.019803 | 0.020427 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.00% | 44.24% |
| 全量 Macro-F1 | 57.37% | 58.74% |

验证集：修复 44 · 退化 13 · 新增误标 7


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
| Snorkel/metrics.json | 4ce652325b65c2f6bd4396f088b7ce2eb543af102b58ae6391b0670f7eef1adb | 96b88e963d1af98fc6ee81ba50045bc6edf260cba04d0a1d91435ab87abb50da |
| results/lf_votes.csv | 36e0be492a748bee35ccdbfd4e1d201f0130e9b9727bad34cb3d34f4d554f793 | c99b6c3b832fd32408d33ad76063e2ddd6820de2e20127c863464fd3f2e774b1 |
| Snorkel/weak_labels.csv | 20f9881d5933de0c46c21d1901fc4fef3d965506d54d091a06d649829bcbea6a | c8991d6d4fc7597e739c3a8a9d2535a76e7bb6793392e72a811f330b8d175119 |

</details>
