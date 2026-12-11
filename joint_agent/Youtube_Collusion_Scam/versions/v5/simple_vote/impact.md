# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 198 | 69 |
| LF 覆盖 | 886 → 892 | 268 → 270 |
| LF 新增 / 丢失覆盖 | 15 / 9 | 4 / 2 |
| 聚合输出 | 864 → 875 | 265 → 268 |
| 新增 / 丢失输出 | 24 / 13 | 6 / 3 |
| 预测变化样本 | 38 | 10 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 38 → 43 | 8 → 11 |
| 概率变化样本 | 46 | 13 |
| 最大概率差的均值 | 0.013309 | 0.015693 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 84.74% | 86.36% |
| 全量 Macro-F1 | 91.46% | 92.61% |

验证集：修复 7 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_community_scam_warning_no_endorsement | 22 | 8 |
| lf_fiat_gold_value_debate_no_pitch | 109 | 35 |
| lf_casual_price_banter_no_pitch | 80 | 37 |
| lf_portfolio_growth_strategy_testimonial | 21 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 00c7206eb98bac53727d842875f33fa44e71c6b3778300550dfb8955383a8356 | 8f85e9d7ce34b9067858566a6fccc73bc059c0b0d3b84b5f48b5d4f9f72b8834 |
| results/lf_votes.csv | 689b5a0971a8e29770664c6c38db417209477a26652539cd0fa867126ecd2875 | e402758227048b53a4c424f2266f7c5a9873709ecfbd63463db5240051914ad0 |
| simple_vote/weak_labels.csv | 362e1bfd59ef0597747ec1486118472aaddd7cf3487fbb8d5a44036e865c74de | 61f4e587d423976008b55df3a0a9662068461b16fd009a6c68cf7bfdc132c3f5 |

</details>
