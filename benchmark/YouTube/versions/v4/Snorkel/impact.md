# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 286 | 43 |
| LF 覆盖 | 885 → 962 | 79 → 88 |
| LF 新增 / 丢失覆盖 | 77 / 0 | 9 / 0 |
| 聚合输出 | 885 → 962 | 79 → 88 |
| 新增 / 丢失输出 | 77 / 0 | 9 / 0 |
| 预测变化样本 | 142 | 12 |
| 类别翻转 | 65 | 3 |
| 投票未变但聚合预测变化 | 64 | 3 |
| LF 冲突 | 24 → 25 | 2 → 2 |
| 概率变化样本 | 846 | 71 |
| 最大概率差的均值 | 0.054589 | 0.074955 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.50% | 67.50% |
| 全量 Macro-F1 | 75.10% | 77.29% |

验证集：修复 9 · 退化 3 · 新增误标 3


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
| Snorkel/metrics.json | ed1b18d47ad110ecced7414e000990efe70eb2201786b680844ccc9af0027909 | bc41edb904c60430594f74bf7140cc352bf421743395e0de389898dd5f2d39ba |
| results/lf_votes.csv | 764e6e3275fcf3b500539bb547abca962d3fa2bf1f6670ba9f70717038c58ae7 | 9a36b867fb67d46d60cd9a96bdbee4cea49fe801b7c5ab5ccbb6d6fe390925bd |
| Snorkel/weak_labels.csv | 93f6449e29feb3b84cb9ca8a78c0eab830e9fa9b1dadbf1fd067c644ec5495a7 | 5b90a51f8cbaf0c7996ae34b840f05c518fa4e45bff626e2d54b30c20da93a0a |

</details>
