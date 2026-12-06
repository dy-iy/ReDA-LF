# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 546 | 151 |
| LF 覆盖 | 522 → 938 | 140 → 254 |
| LF 新增 / 丢失覆盖 | 416 / 0 | 114 / 0 |
| 聚合输出 | 520 → 934 | 139 → 252 |
| 新增 / 丢失输出 | 415 / 1 | 114 / 1 |
| 预测变化样本 | 416 | 115 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 10 | 4 → 6 |
| 概率变化样本 | 420 | 117 |
| 最大概率差的均值 | 0.166401 | 0.188041 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.13% | 81.17% |
| 全量 Macro-F1 | 56.14% | 89.73% |

验证集：修复 112 · 退化 1 · 新增误标 2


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
| simple_vote/metrics.json | 15b4e7aa682d2f08cbaf114d6b2f16ea769c8484d800c69f31bd09db86cd76cd | e1e8c662623cf655e87302bd3ee45deae95cb06531aea71f6c246fe5b2b0e646 |
| results/lf_votes.csv | f8341ee8b5cd1b6ba79329ac843238bda733c3a45d10cbfa528917de74579bbc | 93a9efb776a3125c9cb69878b71a6c8f34aae81a5bb5476d0ec5e3087eec8f16 |
| simple_vote/weak_labels.csv | 9e983d4c5add6f18c6c1a6fc1df8d46a7f05121217d1e6646b7ff59a6fb413bb | 335a00f44c68ac5ef01f73d50afb37749d3ffe4d6551ac289349a169101f0c6f |

</details>
