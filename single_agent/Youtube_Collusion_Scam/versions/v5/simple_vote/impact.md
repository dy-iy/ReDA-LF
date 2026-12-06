# v3 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 308 | 78 |
| LF 覆盖 | 938 → 1031 | 254 → 277 |
| LF 新增 / 丢失覆盖 | 103 / 10 | 27 / 4 |
| 聚合输出 | 934 → 1011 | 252 → 275 |
| 新增 / 丢失输出 | 100 / 23 | 27 / 4 |
| 预测变化样本 | 128 | 33 |
| 类别翻转 | 5 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 10 → 39 | 6 → 7 |
| 概率变化样本 | 142 | 35 |
| 最大概率差的均值 | 0.055626 | 0.056439 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 81.17% | 87.99% |
| 全量 Macro-F1 | 89.73% | 93.29% |

验证集：修复 26 · 退化 5 · 新增误标 3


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
| simple_vote/metrics.json | e1e8c662623cf655e87302bd3ee45deae95cb06531aea71f6c246fe5b2b0e646 | 5310e37911d83a1b9db8dcae4adc0972ca1bba99c9d70f7b09549fc31d3dd093 |
| results/lf_votes.csv | 93a9efb776a3125c9cb69878b71a6c8f34aae81a5bb5476d0ec5e3087eec8f16 | b4693f512aa5c696180e27aa9eca1767b3ce6ec94253c3af6d022970d5111263 |
| simple_vote/weak_labels.csv | 335a00f44c68ac5ef01f73d50afb37749d3ffe4d6551ac289349a169101f0c6f | 6b34aca6e348a0cef9de5593aab449a048bb4a6df3d5c6b1ab7058d9492acf75 |

</details>
