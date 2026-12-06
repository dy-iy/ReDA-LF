# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 744 | 194 |
| LF 覆盖 | 938 → 1058 | 254 → 275 |
| LF 新增 / 丢失覆盖 | 120 / 0 | 21 / 0 |
| 聚合输出 | 938 → 1058 | 254 → 275 |
| 新增 / 丢失输出 | 120 / 0 | 21 / 0 |
| 预测变化样本 | 161 | 30 |
| 类别翻转 | 41 | 9 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 10 → 118 | 6 → 35 |
| 概率变化样本 | 681 | 159 |
| 最大概率差的均值 | 0.084060 | 0.077986 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.49% | 84.09% |
| 全量 Macro-F1 | 89.75% | 89.06% |

验证集：修复 16 · 退化 8 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_named_expert_cross_speaker_returns | 416 | 122 |
| lf_multiple_returns_broad_referral | 236 | 59 |
| lf_obfuscated_contact_with_testimonials | 457 | 126 |
| lf_benign_crypto_talk_without_solicitation | 211 | 42 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cd281a317d659b83b968098bd59ae07791ef0a0d16e703d604b892b516559b93 | 9ab80bc091980a38913c8a94bdc0a141a3c61f0839ff7809740bceefc3228150 |
| results/lf_votes.csv | 93a9efb776a3125c9cb69878b71a6c8f34aae81a5bb5476d0ec5e3087eec8f16 | f604c4eb26cf246820684bebec78c907023e484923f4bd74c1e9482706388995 |
| Snorkel/weak_labels.csv | 7b22018ca9eafec3387b0e51c0ec830d2693be8566adad64a38ed80204e9e9f6 | a9e9f17f10d544a58582e1f13c7dac6c483cc709a3ff17e27386f57d33671421 |

</details>
