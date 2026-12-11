# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 2159 | 299 |
| LF 覆盖 | 1558 → 3495 | 227 → 496 |
| LF 新增 / 丢失覆盖 | 1937 / 0 | 269 / 0 |
| 聚合输出 | 1554 → 3474 | 227 → 491 |
| 新增 / 丢失输出 | 1934 / 14 | 269 / 5 |
| 预测变化样本 | 1948 | 274 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 26 | 0 → 5 |
| 概率变化样本 | 1951 | 274 |
| 最大概率差的均值 | 0.069560 | 0.068500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.80% | 21.15% |
| 全量 Macro-F1 | 16.81% | 30.34% |

验证集：修复 211 · 退化 4 · 新增误标 58


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_res_one_vocative_gendered_slur | 338 | 35 |
| lf_res_one_negative_generalization | 92 | 17 |
| lf_res_one_objectifying_trope | 43 | 4 |
| lf_res_zero_neutral_short_question | 1693 | 243 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3dcb94b122b3ece5cf386310a0016064e206d4de01eb16985a5605767660f256 | c3e755f021b7d0d8f960f9f23c0e4df691409c378937aff7dad7083c60076658 |
| results/lf_votes.csv | c8ef7422cd57a34f8e4b8cfd998481be9a9a358d5eaa1e59985b063769ab105c | 7f0cf72d5a146c0e4012f442bde060ecc863424723c7775ebb99904a453be33b |
| simple_vote/weak_labels.csv | d1270efbfe31a0bfdf0cf8e7bf4fe3b5ea9dfc8fef43d84bb51918ea47f56a33 | 8af3a1001490e78072e6ed1e50cff0b355e42b89a1eda585ac44411e91cbdbc6 |

</details>
