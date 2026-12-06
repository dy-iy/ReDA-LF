# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 200 |
| 投票变化样本 | 35 | 17 |
| LF 覆盖 | 578 → 589 | 125 → 126 |
| LF 新增 / 丢失覆盖 | 12 / 1 | 3 / 2 |
| 聚合输出 | 578 → 589 | 125 → 126 |
| 新增 / 丢失输出 | 12 / 1 | 3 / 2 |
| 预测变化样本 | 13 | 5 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 14 | 4 → 2 |
| 概率变化样本 | 273 | 62 |
| 最大概率差的均值 | 0.004849 | 0.013753 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.50% | 62.00% |
| 全量 Macro-F1 | 74.70% | 76.33% |

验证集：修复 3 · 退化 0 · 新增误标 0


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
| Snorkel/metrics.json | 0095005bef1ea1c50c73d1d28c5ab3702449719bd37b932c3d6ecd60158a21b1 | 4381e5190882d8e1baef2a70f3112f2a828ac6bc55f3beb29f9513f25306ad60 |
| results/lf_votes.csv | 24adda6745a62d16db8a734dfad245c4d424da84c73cdc0ebe0b8276d8fefcd1 | c6dc700b0d7502c37bf2b415eb8ea343084fad800ea807f9d85222dd6293aa36 |
| Snorkel/weak_labels.csv | 8c22ca14b74867cca3f1eb178b4687ddfe927ee6ad6382710b8f8e601ba15bb5 | bfbc2f7a3832fbaf9076bb4beb862c8e17133140447d86f2c6ede452cc603434 |

</details>
