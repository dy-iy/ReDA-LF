# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 673 | 62 |
| LF 覆盖 | 464 → 864 | 37 → 73 |
| LF 新增 / 丢失覆盖 | 400 / 0 | 36 / 0 |
| 聚合输出 | 464 → 864 | 37 → 73 |
| 新增 / 丢失输出 | 400 / 0 | 36 / 0 |
| 预测变化样本 | 409 | 38 |
| 类别翻转 | 9 | 2 |
| 投票未变但聚合预测变化 | 9 | 1 |
| LF 冲突 | 1 → 1 | 0 → 1 |
| 概率变化样本 | 864 | 73 |
| 最大概率差的均值 | 0.164677 | 0.208810 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 57.50% |
| 全量 Macro-F1 | 45.91% | 71.28% |

验证集：修复 35 · 退化 2 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_positive_praise_ham | 294 | 38 |
| lf_checkout_share_promo | 266 | 15 |
| lf_reciprocal_engagement_spam | 114 | 7 |
| lf_emotional_impact_ham | 4 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fff7658bfd5e854a4727bf7fabda319bd1178ed2e383a74cc8539878f450d2c7 | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a |
| Snorkel/weak_labels.csv | ca182259416c543366779ef373d06cebb92fb825263967d85341ceea07e94db1 | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe |

</details>
