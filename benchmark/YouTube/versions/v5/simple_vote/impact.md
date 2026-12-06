# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 348 | 18 |
| LF 覆盖 | 962 → 996 | 88 → 93 |
| LF 新增 / 丢失覆盖 | 36 / 2 | 6 / 1 |
| 聚合输出 | 947 → 980 | 86 → 92 |
| 新增 / 丢失输出 | 45 / 12 | 7 / 1 |
| 预测变化样本 | 57 | 8 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 25 → 17 | 2 → 1 |
| 概率变化样本 | 58 | 8 |
| 最大概率差的均值 | 0.015125 | 0.033333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.83% | 76.67% |
| 全量 Macro-F1 | 81.94% | 86.35% |

验证集：修复 7 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 22636b13408ef7585f97c46cf689542c869cd010c01de39409461d6c82123b8f | 15159958e87169c2bef9f0750b81d2178b7814e61d01917adc985967fb45e987 |
| results/lf_votes.csv | 9a36b867fb67d46d60cd9a96bdbee4cea49fe801b7c5ab5ccbb6d6fe390925bd | 44aa2e34936fd6283d9138add5b9ae7e3a8419f1d285d469785b117c483517cc |
| simple_vote/weak_labels.csv | 2c047537272c133e8f14e1eaaf05b3f98dada3d19b074030908e7dea4b780e82 | d4bec4b58c1d2a7d0295ed556fa2e1beb0747f01f0044b568d2d46220eec8ca6 |

</details>
