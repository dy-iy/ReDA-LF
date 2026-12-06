# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 659 | 222 |
| LF 覆盖 | 619 → 799 | 204 → 260 |
| LF 新增 / 丢失覆盖 | 185 / 5 | 56 / 0 |
| 聚合输出 | 612 → 776 | 203 → 256 |
| 新增 / 丢失输出 | 177 / 13 | 56 / 3 |
| 预测变化样本 | 190 | 59 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 57 | 2 → 12 |
| 概率变化样本 | 225 | 67 |
| 最大概率差的均值 | 0.082757 | 0.102543 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 64.94% | 79.55% |
| 全量 Macro-F1 | 78.75% | 87.29% |

验证集：修复 48 · 退化 3 · 新增误标 8


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_market_banter | 50 | 14 |
| lf_market_vs_solicitation_net | 349 | 120 |
| lf_pronoun_mentor_chain | 320 | 100 |
| lf_dm_channel_promo_with_testimony | 17 | 9 |
| lf_channel_meta_critique | 24 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | eaceccb9a2f94c15c467998d5cf139449a192f8da5822fbbe6b0d251f438f825 | bcdc0cfb62e6771a13a83a163a77b5bf317f04f28ba78b2200aca4f492b15aea |
| results/lf_votes.csv | 2ea4be521ab82c3b46e3056e8dc2bc38442882b62f43383511e6198770ec4b10 | ec62d356d0a9dde8214258a6bc3f8096cbbdc3234eb83d62957d2fd975c7e697 |
| simple_vote/weak_labels.csv | 10b49d3a1c558655fe59905992a9f378a6a71c62e84a89212e8c73b179eaa760 | 666a0fd17c96009a4e7d7f51a5cf7fc0a58316d38a4818d5622e3c1d21cb9ff8 |

</details>
