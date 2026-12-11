# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 816 | 250 |
| LF 覆盖 | 309 → 852 | 96 → 262 |
| LF 新增 / 丢失覆盖 | 543 / 0 | 166 / 0 |
| 聚合输出 | 309 → 852 | 96 → 262 |
| 新增 / 丢失输出 | 543 / 0 | 166 / 0 |
| 预测变化样本 | 543 | 168 |
| 类别翻转 | 0 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 132 | 0 → 40 |
| 概率变化样本 | 729 | 218 |
| 最大概率差的均值 | 0.101851 | 0.129580 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.52% | 78.57% |
| 全量 Macro-F1 | 45.17% | 85.15% |

验证集：修复 149 · 退化 1 · 新增误标 19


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
| Snorkel/metrics.json | 3cf5a9c1909d2f8720dcd5a3bda7bf0794058fe3734d3d736708a980b6d1188f | 39734909b77e50d861368bd5f58d66069175ac4e0c90449c8cdd617efbd39e07 |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | 22e9667d6bbfb9c2ab65ffed5d431574a193866af8d9e113f055b3654758a29d |
| Snorkel/weak_labels.csv | afc7731ff5cebfd707e20b05aab03834a1916ded867c8674d879e43072b4d5bd | 2915ed79fe247bc2b5281dac95a34e389169bacca73c4c8a636ecf16ee31fa67 |

</details>
