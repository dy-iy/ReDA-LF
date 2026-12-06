# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 744 | 194 |
| LF 覆盖 | 938 → 1058 | 254 → 275 |
| LF 新增 / 丢失覆盖 | 120 / 0 | 21 / 0 |
| 聚合输出 | 934 → 1003 | 252 → 257 |
| 新增 / 丢失输出 | 121 / 52 | 23 / 18 |
| 预测变化样本 | 191 | 44 |
| 类别翻转 | 18 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 10 → 118 | 6 → 35 |
| 概率变化样本 | 232 | 56 |
| 最大概率差的均值 | 0.086339 | 0.080525 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.17% | 79.87% |
| 全量 Macro-F1 | 89.73% | 87.36% |

验证集：修复 16 · 退化 20 · 新增误标 10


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
| simple_vote/metrics.json | e1e8c662623cf655e87302bd3ee45deae95cb06531aea71f6c246fe5b2b0e646 | a96163f1bf3ef69266f554788f6c64b4aaf7df1236c08b4f23b3b691b0e8ee79 |
| results/lf_votes.csv | 93a9efb776a3125c9cb69878b71a6c8f34aae81a5bb5476d0ec5e3087eec8f16 | f604c4eb26cf246820684bebec78c907023e484923f4bd74c1e9482706388995 |
| simple_vote/weak_labels.csv | 335a00f44c68ac5ef01f73d50afb37749d3ffe4d6551ac289349a169101f0c6f | 470254a32a85f1ba2b5be2e61a9422ea4feb692a7d3d5ab8fd40b0a4ac4ef2cc |

</details>
