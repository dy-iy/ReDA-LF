# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 564 | 53 |
| LF 覆盖 | 464 → 815 | 37 → 68 |
| LF 新增 / 丢失覆盖 | 351 / 0 | 31 / 0 |
| 聚合输出 | 464 → 815 | 37 → 68 |
| 新增 / 丢失输出 | 351 / 0 | 31 / 0 |
| 预测变化样本 | 362 | 34 |
| 类别翻转 | 11 | 3 |
| 投票未变但聚合预测变化 | 9 | 1 |
| LF 冲突 | 1 → 5 | 0 → 3 |
| 概率变化样本 | 815 | 68 |
| 最大概率差的均值 | 0.127525 | 0.172177 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 52.50% |
| 全量 Macro-F1 | 45.91% | 66.34% |

验证集：修复 30 · 退化 3 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_affection_balance | 328 | 39 |
| lf_spam_share_boilerplate | 198 | 10 |
| lf_spam_repetition_flood | 36 | 5 |
| lf_ham_personal_feeling | 86 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fff7658bfd5e854a4727bf7fabda319bd1178ed2e383a74cc8539878f450d2c7 | 34deff14405a3c3bb3646b2b1753fa2dc300d057e4d2a016810ee58d833018c3 |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | 1ca77c989a8192faf38baf83f3a41f8e44dc4f249f951ac81e5f4a8ed8846b01 |
| Snorkel/weak_labels.csv | ca182259416c543366779ef373d06cebb92fb825263967d85341ceea07e94db1 | 971b6b857472755c6d947ce5acb074739cd275dd9ba4fb25e1826d907c153841 |

</details>
