# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 100 |
| 投票变化样本 | 2127 | 51 |
| LF 覆盖 | 266 → 2212 | 6 → 53 |
| LF 新增 / 丢失覆盖 | 1946 / 0 | 47 / 0 |
| 聚合输出 | 266 → 2211 | 6 → 53 |
| 新增 / 丢失输出 | 1946 / 1 | 47 / 0 |
| 预测变化样本 | 1947 | 47 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 1 | 0 → 0 |
| 概率变化样本 | 1947 | 47 |
| 最大概率差的均值 | 0.212973 | 0.235000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 6.00% | 53.00% |
| 全量 Macro-F1 | 22.08% | 76.56% |

验证集：修复 47 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_long_promo_digits | 252 | 8 |
| lf_ham_personal_chat | 1855 | 41 |
| lf_ham_short_ack | 20 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 654da57673bb5c3e17018600d4699b5ec4fdcf1f552a7d018433080d02d74a6f | 9d8690e54ba9211e25e7226df61083399c02b024bfff100e88f46efed07ce0e1 |
| results/lf_votes.csv | e71424aa4724c2ddf1822c88d7599ebe088f47562f55522ef0f4dd9b20bf5562 | 4162e66d3f528da7627bff902665f9c91a3c8a6deda28b1d92c9f9f4d3a86bce |
| simple_vote/weak_labels.csv | f11ada8127bdc01d672be02836cd76ad8d9679d4230aeaf782c839f1ecfdcd17 | dba33618da46aa5207433739a26241917664ad8e25516b9ecb9388c0cc1ed37c |

</details>
