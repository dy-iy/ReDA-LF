# v3 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 308 | 78 |
| LF 覆盖 | 938 → 1031 | 254 → 277 |
| LF 新增 / 丢失覆盖 | 103 / 10 | 27 / 4 |
| 聚合输出 | 938 → 1031 | 254 → 277 |
| 新增 / 丢失输出 | 103 / 10 | 27 / 4 |
| 预测变化样本 | 130 | 34 |
| 类别翻转 | 17 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 10 → 39 | 6 → 7 |
| 概率变化样本 | 665 | 164 |
| 最大概率差的均值 | 0.057207 | 0.058915 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.49% | 87.66% |
| 全量 Macro-F1 | 89.75% | 92.59% |

验证集：修复 25 · 退化 6 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_repeated_named_expert_social_proof | 83 | 15 |
| lf_contact_with_social_proof | 70 | 14 |
| lf_benign_crypto_market_chat | 181 | 53 |
| lf_named_consultant_referral_cluster | 1 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cd281a317d659b83b968098bd59ae07791ef0a0d16e703d604b892b516559b93 | 1ff6d3e61ddb70faa13e61aba828bdeab4379cd8d14013b57970fcaddd2feb8a |
| results/lf_votes.csv | 93a9efb776a3125c9cb69878b71a6c8f34aae81a5bb5476d0ec5e3087eec8f16 | b4693f512aa5c696180e27aa9eca1767b3ce6ec94253c3af6d022970d5111263 |
| Snorkel/weak_labels.csv | 7b22018ca9eafec3387b0e51c0ec830d2693be8566adad64a38ed80204e9e9f6 | 9aab82e8f1046a3a06afee4b557cea7c5f60f0d57599b5a0608761790291d72b |

</details>
