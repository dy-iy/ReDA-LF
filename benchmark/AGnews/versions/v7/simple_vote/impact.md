# v6 → v7 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 11375 | 1463 |
| LF 覆盖 | 51238 → 54305 | 6397 → 6827 |
| LF 新增 / 丢失覆盖 | 3067 / 0 | 430 / 0 |
| 聚合输出 | 49201 → 52283 | 6143 → 6579 |
| 新增 / 丢失输出 | 3286 / 204 | 464 / 28 |
| 预测变化样本 | 3490 | 492 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4278 → 4517 | 434 → 463 |
| 概率变化样本 | 4283 | 575 |
| 最大概率差的均值 | 0.025941 | 0.029045 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 46.55% | 50.03% |
| 全量 Macro-F1 | 61.62% | 64.54% |

验证集：修复 433 · 退化 15 · 新增误标 31


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_match_context | 5076 | 798 |
| lf_world_lethal_conflict_report | 2068 | 177 |
| lf_business_financial_metrics | 3218 | 330 |
| lf_business_labor_consumer_macro | 978 | 156 |
| lf_world_diplomatic_junta | 156 | 26 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4b240aa65770a8aca7fe67eb52b6d6a1d6f5962e8733f1011d57447efa055038 | d0675d785c67de3a338cd4bb3bf12283fe19a557c070242ca0ddae8436736559 |
| results/lf_votes.csv | 0228126e82c74973454ceaf43eeb1997cdcf98abba82e3e63cd14359cc1cba75 | 725f82deffb078a55f75502f4c4742b6c8b9bb6078ffff5e2db7b7d31c4ed9f0 |
| simple_vote/weak_labels.csv | fb1b315f257865d67c9ca78486ff53af1ccce9efbbdc24707e4078831b95ee3b | 8705cccf302cde727a92369ebe3a12a980c09da6e2fbd14337335fe5d4749af4 |

</details>
