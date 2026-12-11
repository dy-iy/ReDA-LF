# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 198 | 69 |
| LF 覆盖 | 886 → 892 | 268 → 270 |
| LF 新增 / 丢失覆盖 | 15 / 9 | 4 / 2 |
| 聚合输出 | 886 → 892 | 268 → 270 |
| 新增 / 丢失输出 | 15 / 9 | 4 / 2 |
| 预测变化样本 | 39 | 10 |
| 类别翻转 | 15 | 4 |
| 投票未变但聚合预测变化 | 6 | 1 |
| LF 冲突 | 38 → 43 | 8 → 11 |
| 概率变化样本 | 589 | 169 |
| 最大概率差的均值 | 0.027161 | 0.034694 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 85.06% | 86.69% |
| 全量 Macro-F1 | 91.28% | 92.67% |

验证集：修复 7 · 退化 2 · 新增误标 1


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
| Snorkel/metrics.json | 989ad1d837b6468bacd791f927e20a147edf4a66c14d989695de20be5dbd0a4a | 06d0d6473482273acb1473403027570c5d7efe18ddcaaed9f27d813e6a010992 |
| results/lf_votes.csv | 689b5a0971a8e29770664c6c38db417209477a26652539cd0fa867126ecd2875 | e402758227048b53a4c424f2266f7c5a9873709ecfbd63463db5240051914ad0 |
| Snorkel/weak_labels.csv | 1dcbc4cd8ba080b14a34896791229dc5544e88b89c8c4239b3834177c2d29b65 | 7e37abf71e9ebeb08c38f7e521eccfee34a97eee9b5e4da748f3e47343186252 |

</details>
