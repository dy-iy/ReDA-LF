# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 446 | 125 |
| LF 覆盖 | 309 → 522 | 96 → 140 |
| LF 新增 / 丢失覆盖 | 213 / 0 | 44 / 0 |
| 聚合输出 | 309 → 520 | 96 → 139 |
| 新增 / 丢失输出 | 213 / 2 | 44 / 1 |
| 预测变化样本 | 218 | 47 |
| 类别翻转 | 3 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 5 | 0 → 4 |
| 概率变化样本 | 218 | 48 |
| 最大概率差的均值 | 0.087182 | 0.078463 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.52% | 45.13% |
| 全量 Macro-F1 | 45.17% | 56.14% |

验证集：修复 46 · 退化 1 · 新增误标 0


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
| simple_vote/metrics.json | 6cfe0e5291a034d6c9b9e01f01c58c92c1967791c1a8b4c319ad84542e6b5e8c | 15b4e7aa682d2f08cbaf114d6b2f16ea769c8484d800c69f31bd09db86cd76cd |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | f8341ee8b5cd1b6ba79329ac843238bda733c3a45d10cbfa528917de74579bbc |
| simple_vote/weak_labels.csv | f8f5a5e79a36bb3d6ed62f87cf1f6ba81182554f04c0e5af7d617ac8632d7b6f | 9e983d4c5add6f18c6c1a6fc1df8d46a7f05121217d1e6646b7ff59a6fb413bb |

</details>
