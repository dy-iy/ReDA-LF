# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 361 | 52 |
| LF 覆盖 | 2173 → 2394 | 332 → 354 |
| LF 新增 / 丢失覆盖 | 228 / 7 | 28 / 6 |
| 聚合输出 | 2173 → 2394 | 332 → 354 |
| 新增 / 丢失输出 | 228 / 7 | 28 / 6 |
| 预测变化样本 | 420 | 64 |
| 类别翻转 | 185 | 30 |
| 投票未变但聚合预测变化 | 85 | 15 |
| LF 冲突 | 22 → 29 | 5 → 5 |
| 概率变化样本 | 2401 | 360 |
| 最大概率差的均值 | 0.006883 | 0.007106 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.75% | 14.35% |
| 全量 Macro-F1 | 14.91% | 20.46% |

验证集：修复 33 · 退化 1 · 新增误标 25


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_report | 7 | 5 |
| lf_sexist_generalized_negative | 13 | 2 |
| lf_sexist_degrading_female_noun | 243 | 31 |
| lf_sexist_negative_women_generalization | 112 | 15 |
| lf_sexist_female_stereotype | 14 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 850a4855c432fe254957777157ed6936d69a233aa2385ef394347298261cdb6d | 0a82ff6cc328d55d8e56e422af680176d5e1c6db32ebed043561020274f34ca1 |
| results/lf_votes.csv | a4d4dce63b93d06d135dbfa5e306d2f37cd6b4122a2295d48eef64c648fae9eb | 26de70ae695cda1f26d65a8cf0ca8e8d895c9d540bf73667df02f53cbbba0764 |
| Snorkel/weak_labels.csv | 1b65913686fece75d8b527eff4325d7f4db28ddca3ed1cd09ec2aba8621bc899 | 046df058d311a58525f038034c5749a32ef5c498b54c2e1c1bb42fcc46e094b9 |

</details>
