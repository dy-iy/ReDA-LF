# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 446 | 125 |
| LF 覆盖 | 309 → 522 | 96 → 140 |
| LF 新增 / 丢失覆盖 | 213 / 0 | 44 / 0 |
| 聚合输出 | 309 → 522 | 96 → 140 |
| 新增 / 丢失输出 | 213 / 0 | 44 / 0 |
| 预测变化样本 | 218 | 48 |
| 类别翻转 | 5 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 5 | 0 → 4 |
| 概率变化样本 | 399 | 96 |
| 最大概率差的均值 | 0.102558 | 0.095040 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.52% | 44.81% |
| 全量 Macro-F1 | 45.17% | 55.29% |

验证集：修复 46 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_repeated_named_expert_social_proof | 340 | 102 |
| lf_multispeaker_investment_social_proof | 386 | 117 |
| lf_contact_with_social_proof | 204 | 67 |
| lf_named_referral_with_social_proof | 168 | 58 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3cf5a9c1909d2f8720dcd5a3bda7bf0794058fe3734d3d736708a980b6d1188f | 2940ead453cd4d24045c51dea1613d1f50b1794798c92ca1171545e3acfa1fef |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | f8341ee8b5cd1b6ba79329ac843238bda733c3a45d10cbfa528917de74579bbc |
| Snorkel/weak_labels.csv | afc7731ff5cebfd707e20b05aab03834a1916ded867c8674d879e43072b4d5bd | 47a86deb5514206e41707d8213bc854993f024fe0e61e6d074cd6c844c3f3f80 |

</details>
