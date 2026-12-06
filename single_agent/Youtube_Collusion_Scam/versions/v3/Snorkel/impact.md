# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 546 | 151 |
| LF 覆盖 | 522 → 938 | 140 → 254 |
| LF 新增 / 丢失覆盖 | 416 / 0 | 114 / 0 |
| 聚合输出 | 522 → 938 | 140 → 254 |
| 新增 / 丢失输出 | 416 / 0 | 114 / 0 |
| 预测变化样本 | 416 | 115 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 10 | 4 → 6 |
| 概率变化样本 | 549 | 136 |
| 最大概率差的均值 | 0.115990 | 0.131973 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.81% | 81.49% |
| 全量 Macro-F1 | 55.29% | 89.75% |

验证集：修复 113 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_benign_crypto_market_chat | 379 | 102 |
| lf_pure_scam_warning_thread | 129 | 40 |
| lf_repeated_promo_contact_spam | 10 | 0 |
| lf_named_consultant_referral_cluster | 61 | 21 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2940ead453cd4d24045c51dea1613d1f50b1794798c92ca1171545e3acfa1fef | cd281a317d659b83b968098bd59ae07791ef0a0d16e703d604b892b516559b93 |
| results/lf_votes.csv | f8341ee8b5cd1b6ba79329ac843238bda733c3a45d10cbfa528917de74579bbc | 93a9efb776a3125c9cb69878b71a6c8f34aae81a5bb5476d0ec5e3087eec8f16 |
| Snorkel/weak_labels.csv | 47a86deb5514206e41707d8213bc854993f024fe0e61e6d074cd6c844c3f3f80 | 7b22018ca9eafec3387b0e51c0ec830d2693be8566adad64a38ed80204e9e9f6 |

</details>
