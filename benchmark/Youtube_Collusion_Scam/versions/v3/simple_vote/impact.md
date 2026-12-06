# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 356 | 127 |
| LF 覆盖 | 556 → 619 | 183 → 204 |
| LF 新增 / 丢失覆盖 | 64 / 1 | 21 / 0 |
| 聚合输出 | 554 → 612 | 182 → 203 |
| 新增 / 丢失输出 | 65 / 7 | 22 / 1 |
| 预测变化样本 | 72 | 23 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 9 | 2 → 2 |
| 概率变化样本 | 73 | 23 |
| 最大概率差的均值 | 0.028424 | 0.037338 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.79% | 64.94% |
| 全量 Macro-F1 | 73.21% | 78.75% |

验证集：修复 22 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_independent_risk_discussion | 3 | 2 |
| lf_profit_witness_lexicon | 251 | 83 |
| lf_market_cycle_chatter | 87 | 35 |
| lf_channel_clickbait_dissent | 6 | 7 |
| lf_generic_trading_profit_claims | 47 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ae8a17db1df36bdc12125e0ff8cc8b4e9ca0fb056778567afdfe97bc1c71d23d | eaceccb9a2f94c15c467998d5cf139449a192f8da5822fbbe6b0d251f438f825 |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | 2ea4be521ab82c3b46e3056e8dc2bc38442882b62f43383511e6198770ec4b10 |
| simple_vote/weak_labels.csv | 354feaf9a3055f002995f5f57c1f596773e29c5b6be7f522fbd76f04be760e7f | 10b49d3a1c558655fe59905992a9f378a6a71c62e84a89212e8c73b179eaa760 |

</details>
