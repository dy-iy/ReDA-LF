# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 200 |
| 投票变化样本 | 35 | 17 |
| LF 覆盖 | 578 → 589 | 125 → 126 |
| LF 新增 / 丢失覆盖 | 12 / 1 | 3 / 2 |
| 聚合输出 | 573 → 585 | 123 → 126 |
| 新增 / 丢失输出 | 13 / 1 | 5 / 2 |
| 预测变化样本 | 14 | 7 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 14 | 4 → 2 |
| 概率变化样本 | 18 | 7 |
| 最大概率差的均值 | 0.005736 | 0.017500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.50% | 62.00% |
| 全量 Macro-F1 | 74.00% | 76.33% |

验证集：修复 5 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_multi_speaker_disagreement_zero | 2 | 5 |
| lf_portfolio_allocation_thread_zero | 3 | 1 |
| lf_creator_channel_critique_zero | 27 | 7 |
| lf_hype_mockery_zero | 9 | 4 |
| lf_organic_ticker_debate_zero | 0 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d9dca071a8e6f1cc76f903b66a091b0bfc4122c4b2bbb3bac974afc08fe24b8b | 76154290d7aa249909c7b861cafbf9c05bbee1854eead0c753ca46cd9ce84bd7 |
| results/lf_votes.csv | 24adda6745a62d16db8a734dfad245c4d424da84c73cdc0ebe0b8276d8fefcd1 | c6dc700b0d7502c37bf2b415eb8ea343084fad800ea807f9d85222dd6293aa36 |
| simple_vote/weak_labels.csv | e5e6e8b70f698cd4f9e67959e62c786bf6b7e8260c7823726de1ab6aee255eb0 | e24b75907fa25b290641d00ee3631caed93e6cdc09fb3fdd7031527ec6e3b99b |

</details>
