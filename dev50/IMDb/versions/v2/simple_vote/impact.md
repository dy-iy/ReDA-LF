# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 50 |
| 投票变化样本 | 11308 | 30 |
| LF 覆盖 | 2815 → 11938 | 9 → 33 |
| LF 新增 / 丢失覆盖 | 9145 / 22 | 24 / 0 |
| 聚合输出 | 2771 → 11659 | 8 → 31 |
| 新增 / 丢失输出 | 9008 / 120 | 23 / 0 |
| 预测变化样本 | 9141 | 24 |
| 类别翻转 | 13 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 380 | 1 → 3 |
| 概率变化样本 | 9206 | 24 |
| 最大概率差的均值 | 0.229310 | 0.243333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.00% | 58.00% |
| 全量 Macro-F1 | 20.71% | 69.88% |

验证集：修复 23 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 331 | 1 |
| lf_struct_final_sentence_verdict | 9990 | 26 |
| lf_pat_neg_verdict_phrase | 1525 | 6 |
| lf_lb_neg_net_tail | 1554 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e41bb39ad5f27c3ca0f358d373bd51425749f0093492d48e9d4e4549e663f3fc | 5e6dfe930f046ef0f08ad80da0ed25364f9574fb678dbc215d8bdbc46d09b014 |
| results/lf_votes.csv | 4eccf2e0cc312343b60dee27ec7bef1678dad2d869c37b7ffef1c69736c46cf6 | 331a7d43829e2d6a492a597ff20ae11bed4fb48958b4a7cdddb98e7765518433 |
| simple_vote/weak_labels.csv | 5188954add8ef122d30a7e1f5ae5fd42f1726fbdbc8aaf2716a271c8232ac2bc | cd53916f82113307957b06946c1d98c31636aa13123fc88b15de9189e3eb7fd8 |

</details>
