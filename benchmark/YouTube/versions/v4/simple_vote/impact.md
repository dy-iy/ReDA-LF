# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 286 | 43 |
| LF 覆盖 | 885 → 962 | 79 → 88 |
| LF 新增 / 丢失覆盖 | 77 / 0 | 9 / 0 |
| 聚合输出 | 863 → 947 | 77 → 86 |
| 新增 / 丢失输出 | 86 / 2 | 9 / 0 |
| 预测变化样本 | 88 | 9 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 24 → 25 | 2 → 2 |
| 概率变化样本 | 88 | 9 |
| 最大概率差的均值 | 0.024120 | 0.037500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.33% | 70.83% |
| 全量 Macro-F1 | 76.89% | 81.94% |

验证集：修复 9 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_appreciation_ham | 260 | 40 |
| lf_multilingual_promo_cta | 4 | 1 |
| lf_search_directive_promo | 22 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4f4869c1e181fda4c3f61009f447e6c823d363b84839126585dd99bf3545f3bf | 22636b13408ef7585f97c46cf689542c869cd010c01de39409461d6c82123b8f |
| results/lf_votes.csv | 764e6e3275fcf3b500539bb547abca962d3fa2bf1f6670ba9f70717038c58ae7 | 9a36b867fb67d46d60cd9a96bdbee4cea49fe801b7c5ab5ccbb6d6fe390925bd |
| simple_vote/weak_labels.csv | 8c38a8319ff6d8dc0f71b8957a7eacf1f84536938dd2eb467839a4854819cc98 | 2c047537272c133e8f14e1eaaf05b3f98dada3d19b074030908e7dea4b780e82 |

</details>
