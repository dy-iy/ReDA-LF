# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 356 | 127 |
| LF 覆盖 | 556 → 619 | 183 → 204 |
| LF 新增 / 丢失覆盖 | 64 / 1 | 21 / 0 |
| 聚合输出 | 556 → 619 | 183 → 204 |
| 新增 / 丢失输出 | 64 / 1 | 21 / 0 |
| 预测变化样本 | 71 | 22 |
| 类别翻转 | 6 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 9 | 2 → 2 |
| 概率变化样本 | 418 | 135 |
| 最大概率差的均值 | 0.035289 | 0.045356 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.12% | 65.26% |
| 全量 Macro-F1 | 73.46% | 78.98% |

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
| Snorkel/metrics.json | 94837647a54c9d1d72d8ca4734996105ce45add69688c0a383b80cb4243211be | 3ac2ec5996e28e8c56a99d053cdadd5a6eeb743618bace9bff723098394d1d3f |
| results/lf_votes.csv | bc0e94198fa7c996af4c17824b9584d589759b3ef7df5b55bd75067f276da9fe | 2ea4be521ab82c3b46e3056e8dc2bc38442882b62f43383511e6198770ec4b10 |
| Snorkel/weak_labels.csv | 7aadaaf38dd0ef81f241d822b03083fce9705660e407f8ba6031d3db3435ebf2 | e201dda78fa9989ecdf911a56e34ee2aa2a5bc8b60cd1f2ac8f86a92374b58bc |

</details>
