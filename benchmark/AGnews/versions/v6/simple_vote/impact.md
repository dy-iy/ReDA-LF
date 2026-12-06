# v5 → v6 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 4707 | 753 |
| LF 覆盖 | 50032 → 51238 | 6079 → 6397 |
| LF 新增 / 丢失覆盖 | 1206 / 0 | 318 / 0 |
| 聚合输出 | 47973 → 49201 | 5846 → 6143 |
| 新增 / 丢失输出 | 1343 / 115 | 325 / 28 |
| 预测变化样本 | 1460 | 353 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4150 → 4278 | 405 → 434 |
| 概率变化样本 | 2034 | 383 |
| 最大概率差的均值 | 0.010531 | 0.021273 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.15% | 46.55% |
| 全量 Macro-F1 | 59.42% | 61.62% |

验证集：修复 294 · 退化 6 · 新增误标 31


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_gaming_console | 689 | 166 |
| lf_sports_scoreline_recap | 232 | 160 |
| lf_sports_league_context | 1531 | 224 |
| lf_business_trade_policy | 287 | 70 |
| lf_business_company_results | 2043 | 160 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d13621c23d76d1fc3b683ff4113047d0ea63dee460b0375fa32c4bb35aeadbd3 | 4b240aa65770a8aca7fe67eb52b6d6a1d6f5962e8733f1011d57447efa055038 |
| results/lf_votes.csv | a002fd34cffa1d1cf339f76769852576b3a5e9e53c79694e883b3043d89a69b5 | 0228126e82c74973454ceaf43eeb1997cdcf98abba82e3e63cd14359cc1cba75 |
| simple_vote/weak_labels.csv | 89c728decd6e5a7c44d80af9f9e93ecd25f95cb5ae22efd5cfd2732e523963c6 | fb1b315f257865d67c9ca78486ff53af1ccce9efbbdc24707e4078831b95ee3b |

</details>
