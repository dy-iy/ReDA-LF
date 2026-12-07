# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 416 | 137 |
| LF 覆盖 | 962 → 1009 | 262 → 274 |
| LF 新增 / 丢失覆盖 | 54 / 7 | 15 / 3 |
| 聚合输出 | 962 → 1009 | 262 → 274 |
| 新增 / 丢失输出 | 54 / 7 | 15 / 3 |
| 预测变化样本 | 65 | 18 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 24 | 0 → 3 |
| 概率变化样本 | 769 | 194 |
| 最大概率差的均值 | 0.033502 | 0.031889 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.79% | 86.69% |
| 全量 Macro-F1 | 89.20% | 91.49% |

验证集：修复 12 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_benign_conversation | 10 | 3 |
| lf_lex_broker_trust_consensus | 230 | 71 |
| lf_seeker_to_named_broker_chain | 188 | 56 |
| lf_lex_skeptic_majority_thread | 17 | 8 |
| lf_price_banter_no_pitch | 94 | 42 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 4370cb5a5b5419170750007cbeb01025092e956ee40d86b0d08bd711ddd725cf | eafdbfcb05a8e277078604f599c5d3cb51b9a2569342e30dd522aef6bbd12cca |
| results/lf_votes.csv | 78804240117ac6ed5ef10fd0af0e78d391f8deeaf4897968ce143a6ede3980d7 | c856ac2b7c18defc3e718bec432d2d0e9c749f49aead7ec41e2d9a1cba75e0ca |
| Snorkel/weak_labels.csv | d22b773b6b2189c0c4a484f7e1d9299c31c4886023f41430f56b1942254e71d5 | 9149ea669ea32085917967d3d37df6a6f88a00fde5e9a72f937314afd38aea6c |

</details>
