# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 174 | 49 |
| LF 覆盖 | 711 → 728 | 227 → 231 |
| LF 新增 / 丢失覆盖 | 31 / 14 | 7 / 3 |
| 聚合输出 | 711 → 728 | 227 → 231 |
| 新增 / 丢失输出 | 31 / 14 | 7 / 3 |
| 预测变化样本 | 45 | 10 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 10 | 3 → 3 |
| 概率变化样本 | 367 | 108 |
| 最大概率差的均值 | 0.017125 | 0.016028 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 72.08% | 74.03% |
| 全量 Macro-F1 | 83.54% | 85.10% |

验证集：修复 7 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 65 | 18 |
| lf_asset_technical_debate | 3 | 1 |
| lf_altcoin_organic_chat_balance | 74 | 28 |
| lf_fiat_inflation_debate_balance | 24 | 7 |
| lf_private_channel_solicitation | 38 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4c0a295e9db1aaf646c52ceed3c9005474f35f6790f6bff2dac1a83ffae65087 | 1dc8581f6b17cebb5b50aaa60f3c06568e90ff34b91513a7f8836b0762d8bfa9 |
| results/lf_votes.csv | 887bee349c27b1c65e10547449c3d70f08c4c2fd9cf65f5f8d562ba7f672328e | f8cd16aed5d2bc92dbcacce619d2ed0949fc6e0f1d92042170d45901b41c2650 |
| Snorkel/weak_labels.csv | 3cdcab58faf4b0dfaa5e707bc33f491b3ded6a6e1a8a2b08ad5aa4c1a507b20e | 72e710fbdfcf9c2812f517cb98ed3edda93227b8653831029e8e40f18f152d7c |

</details>
