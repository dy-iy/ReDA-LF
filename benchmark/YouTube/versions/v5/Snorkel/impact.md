# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 348 | 18 |
| LF 覆盖 | 962 → 996 | 88 → 93 |
| LF 新增 / 丢失覆盖 | 36 / 2 | 6 / 1 |
| 聚合输出 | 962 → 996 | 88 → 93 |
| 新增 / 丢失输出 | 36 / 2 | 6 / 1 |
| 预测变化样本 | 110 | 14 |
| 类别翻转 | 72 | 7 |
| 投票未变但聚合预测变化 | 64 | 6 |
| LF 冲突 | 25 → 17 | 2 → 1 |
| 概率变化样本 | 994 | 94 |
| 最大概率差的均值 | 0.067738 | 0.094395 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.50% | 71.67% |
| 全量 Macro-F1 | 77.29% | 79.82% |

验证集：修复 9 · 退化 4 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_positive_praise_ham | 23 | 2 |
| lf_engagement_cluster_no_opinion | 74 | 5 |
| lf_negative_song_reaction_ham | 9 | 2 |
| lf_checkout_possessive_content | 244 | 7 |
| lf_song_emotion_lexicon_ham | 22 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bc41edb904c60430594f74bf7140cc352bf421743395e0de389898dd5f2d39ba | c36bcf850550f920f8b0e628ecab1929c0fd01f96423bf69569650eb9ec20bc1 |
| results/lf_votes.csv | 9a36b867fb67d46d60cd9a96bdbee4cea49fe801b7c5ab5ccbb6d6fe390925bd | 44aa2e34936fd6283d9138add5b9ae7e3a8419f1d285d469785b117c483517cc |
| Snorkel/weak_labels.csv | 5b90a51f8cbaf0c7996ae34b840f05c518fa4e45bff626e2d54b30c20da93a0a | 17244b01129a630c260e94e441e45cbd1d738f4808721c4721552e00a4b4f840 |

</details>
