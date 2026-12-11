# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 648 | 77 |
| LF 覆盖 | 464 → 857 | 37 → 89 |
| LF 新增 / 丢失覆盖 | 393 / 0 | 52 / 0 |
| 聚合输出 | 464 → 857 | 37 → 89 |
| 新增 / 丢失输出 | 393 / 0 | 52 / 0 |
| 预测变化样本 | 393 | 53 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 5 | 0 → 1 |
| 概率变化样本 | 857 | 89 |
| 最大概率差的均值 | 0.157241 | 0.253690 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 67.50% |
| 全量 Macro-F1 | 45.91% | 75.73% |

验证集：修复 46 · 退化 1 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_affection_eval | 446 | 57 |
| lf_check_creator_selfplug | 122 | 12 |
| lf_personal_media_impact | 85 | 15 |
| lf_repetitive_promo_burst | 16 | 2 |
| lf_imperative_channel_subscribe | 95 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fff7658bfd5e854a4727bf7fabda319bd1178ed2e383a74cc8539878f450d2c7 | 5a0c488f7508e6363424acc70cac46349524e70038e0b6c0adff627a1fe5d4dc |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | 573fefba05deb1ce6f5ad3f9a49efb64b362845457c2a8769de23f6fe0c3d205 |
| Snorkel/weak_labels.csv | ca182259416c543366779ef373d06cebb92fb825263967d85341ceea07e94db1 | bf9992e87640bfa6d0e0193aea7753380405fdd859fd976090b679f0aff37867 |

</details>
