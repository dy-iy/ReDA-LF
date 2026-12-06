# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 659 | 222 |
| LF 覆盖 | 619 → 799 | 204 → 260 |
| LF 新增 / 丢失覆盖 | 185 / 5 | 56 / 0 |
| 聚合输出 | 619 → 799 | 204 → 260 |
| 新增 / 丢失输出 | 185 / 5 | 56 / 0 |
| 预测变化样本 | 192 | 56 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 57 | 2 → 12 |
| 概率变化样本 | 534 | 171 |
| 最大概率差的均值 | 0.058534 | 0.068606 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.26% | 80.84% |
| 全量 Macro-F1 | 78.98% | 88.15% |

验证集：修复 48 · 退化 0 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 50 | 14 |
| lf_market_vs_solicitation_net | 349 | 120 |
| lf_pronoun_mentor_chain | 320 | 100 |
| lf_dm_channel_promo_with_testimony | 17 | 9 |
| lf_channel_meta_critique | 24 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3ac2ec5996e28e8c56a99d053cdadd5a6eeb743618bace9bff723098394d1d3f | fc6dfc71a966d349c6b79fcacc96ec30617cb43511f98c05ad62f8549b7eb78b |
| results/lf_votes.csv | 2ea4be521ab82c3b46e3056e8dc2bc38442882b62f43383511e6198770ec4b10 | ec62d356d0a9dde8214258a6bc3f8096cbbdc3234eb83d62957d2fd975c7e697 |
| Snorkel/weak_labels.csv | e201dda78fa9989ecdf911a56e34ee2aa2a5bc8b60cd1f2ac8f86a92374b58bc | 325ecf95207869c66c5401869fc5d9bff5087c2db5d82c164429c853f653f4ce |

</details>
