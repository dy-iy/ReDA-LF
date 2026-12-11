# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 816 | 250 |
| LF 覆盖 | 309 → 852 | 96 → 262 |
| LF 新增 / 丢失覆盖 | 543 / 0 | 166 / 0 |
| 聚合输出 | 309 → 793 | 96 → 254 |
| 新增 / 丢失输出 | 494 / 10 | 161 / 3 |
| 预测变化样本 | 504 | 164 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 132 | 0 → 40 |
| 概率变化样本 | 570 | 187 |
| 最大概率差的均值 | 0.211943 | 0.274513 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.52% | 75.65% |
| 全量 Macro-F1 | 45.17% | 82.79% |

验证集：修复 142 · 退化 3 · 新增误标 19


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_organic_market_debate_lexicon | 570 | 177 |
| lf_gratitude_profit_testimonial_chain | 274 | 86 |
| lf_currency_crisis_profit_seeker | 90 | 39 |
| lf_community_scam_warning_no_endorsement | 149 | 47 |
| lf_video_critique_feedback_no_pitch | 12 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6cfe0e5291a034d6c9b9e01f01c58c92c1967791c1a8b4c319ad84542e6b5e8c | 6ce057f11d128bb71a2d892f44b0995b7b3b40990c3260e70fcc6f16942ca990 |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | 22e9667d6bbfb9c2ab65ffed5d431574a193866af8d9e113f055b3654758a29d |
| simple_vote/weak_labels.csv | f8f5a5e79a36bb3d6ed62f87cf1f6ba81182554f04c0e5af7d617ac8632d7b6f | 6e312b113888b20751a06021f3fca34cf7c5ba94cdd0cc946cc42fafb897e659 |

</details>
