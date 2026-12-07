# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1894 | 209 |
| LF 覆盖 | 2865 → 3625 | 322 → 397 |
| LF 新增 / 丢失覆盖 | 764 / 4 | 77 / 2 |
| 聚合输出 | 2865 → 3625 | 322 → 397 |
| 新增 / 丢失输出 | 764 / 4 | 77 / 2 |
| 预测变化样本 | 801 | 81 |
| 类别翻转 | 33 | 2 |
| 投票未变但聚合预测变化 | 5 | 0 |
| LF 冲突 | 40 → 33 | 4 → 3 |
| 概率变化样本 | 3151 | 336 |
| 最大概率差的均值 | 0.034646 | 0.035121 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.60% | 79.40% |
| 全量 Macro-F1 | 83.63% | 91.64% |

验证集：修复 79 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_lexicon_balance_personal | 24 | 4 |
| lf_ham_short_casual_no_commercial | 1435 | 157 |
| lf_ham_casual_ack_short | 564 | 63 |
| lf_spam_adult_ring_cost | 64 | 5 |
| lf_ham_casual_particles | 266 | 32 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c1279bd4851f8159b3b49ef1c7d71749ef8d905a827bef3d32ba6ec09ccd3422 | 91b7c7cbcc8a1a3e7d8b0545e1021d9d829c99add43b0732767807fa738b87aa |
| results/lf_votes.csv | d279161a949a21719ed666719c017909af3c26ce522c412474f3c9abf398e550 | aacba8714de46a350d677b06407cf816c51af26836955bcb4ee360ca32ff5577 |
| Snorkel/weak_labels.csv | 0a5d0dd4971716fa9434fd9e161e294dfa552800fecfecf9a07df049e8eb931f | ff597e8d727203aae2f9a2b3c24767b8301bee5625f094c333b054205761f47f |

</details>
