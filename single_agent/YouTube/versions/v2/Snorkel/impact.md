# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 1072 | 93 |
| LF 覆盖 | 464 → 1179 | 37 → 103 |
| LF 新增 / 丢失覆盖 | 715 / 0 | 66 / 0 |
| 聚合输出 | 464 → 1179 | 37 → 103 |
| 新增 / 丢失输出 | 715 / 0 | 66 / 0 |
| 预测变化样本 | 717 | 66 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 3 | 0 → 0 |
| 概率变化样本 | 1179 | 101 |
| 最大概率差的均值 | 0.256095 | 0.301212 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 81.67% |
| 全量 Macro-F1 | 45.91% | 87.15% |

验证集：修复 62 · 退化 0 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_call_to_action_spam | 479 | 31 |
| lf_short_harmless_ham | 398 | 45 |
| lf_general_public_sentiment_ham | 368 | 45 |
| lf_sales_listing_spam | 0 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fff7658bfd5e854a4727bf7fabda319bd1178ed2e383a74cc8539878f450d2c7 | 38b55f63daad13b6369d5061946a6a59bacaa8689fa6ba9661592e53d0600d84 |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | 6436c5e8e5292c1e07215ed30fd38d98155036ba6e8810fee925a4a9ecdbdb22 |
| Snorkel/weak_labels.csv | ca182259416c543366779ef373d06cebb92fb825263967d85341ceea07e94db1 | 650e5c89f64da334e63d6da184782926534975ec9243c82fa36388f50319b61a |

</details>
