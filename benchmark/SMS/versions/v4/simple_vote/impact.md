# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 420 | 46 |
| LF 覆盖 | 2560 → 2713 | 289 → 312 |
| LF 新增 / 丢失覆盖 | 153 / 0 | 23 / 0 |
| 聚合输出 | 2553 → 2707 | 289 → 312 |
| 新增 / 丢失输出 | 154 / 0 | 23 / 0 |
| 预测变化样本 | 154 | 23 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 20 | 1 → 1 |
| 概率变化样本 | 154 | 23 |
| 最大概率差的均值 | 0.016772 | 0.023000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.60% | 62.20% |
| 全量 Macro-F1 | 81.01% | 83.87% |

验证集：修复 23 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_url_spam | 89 | 8 |
| lf_casual_chat_balance_ham | 215 | 23 |
| lf_short_casual_reply_ham | 96 | 13 |
| lf_arrangement_question_ham | 42 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0da13d379a42219179e570c36e5342dc30e8ef421220ba3d3d61030495225021 | d3e91bbbcde1a0f902dea756469dd0eb6cc5e321f784921acd4a47169b40371b |
| results/lf_votes.csv | 85b82c2cb2a686c8889aae0b605bbccab14f6bd8d2ed41772ec1d72687745467 | e243d1dbb440e8657d496cc96f689f7a7c6fe77da2cb9bffd80fa2b5fc038e2d |
| simple_vote/weak_labels.csv | e9d1eaeb3383c3503c7d08414f02794fc898bcc226233d50b491ffbb43090ae4 | fd24bcee0355362ba6b2040bd31e4750a177916b55a8b5779880879999155326 |

</details>
