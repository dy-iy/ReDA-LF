# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 2801 | 357 |
| LF 覆盖 | 11069 → 11372 | 1349 → 1389 |
| LF 新增 / 丢失覆盖 | 352 / 49 | 49 / 9 |
| 聚合输出 | 10830 → 11106 | 1317 → 1354 |
| 新增 / 丢失输出 | 408 / 132 | 59 / 22 |
| 预测变化样本 | 543 | 82 |
| 类别翻转 | 3 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 608 → 721 | 82 → 99 |
| 概率变化样本 | 722 | 109 |
| 最大概率差的均值 | 0.014259 | 0.017471 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 47.20% | 48.68% |
| 全量 Macro-F1 | 61.80% | 63.16% |

验证集：修复 49 · 退化 12 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_endorsement_pattern | 233 | 30 |
| lf_neg_expectation_gap_lex | 871 | 131 |
| lf_neg_regret_hostility_pattern | 595 | 88 |
| lf_pos_emotional_praise_lex | 1199 | 126 |
| lf_neg_faint_praise_structural | 24 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2ef15934fb955102be2dfdcc1b11396c9a3681d02a95b2e3b06e6bda0fc3c14d | cad33f94f3ec5b92673e85a3abe49687a908d03859a77983bd3c7659da36bb87 |
| results/lf_votes.csv | 3c4f5fa5b3cfd4d7fa48b8d7d85fe082b9f67c14678c0a75f7a6d9c128b13e62 | 7d0d4b167c95ee2a235d285a7bb71ca1ce9bdc11e11519082ae5de70b2350846 |
| simple_vote/weak_labels.csv | 25947cfb174ca163baea8c5d5da2c3c514abf41636fe54271cc56d42df19a663 | a42e3004660bb51a5fc7f70e03f93f1e6deaa9efb2ee3ecdb29eaeead9b0ad8f |

</details>
