# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 416 | 137 |
| LF 覆盖 | 962 → 1009 | 262 → 274 |
| LF 新增 / 丢失覆盖 | 54 / 7 | 15 / 3 |
| 聚合输出 | 954 → 1001 | 262 → 274 |
| 新增 / 丢失输出 | 58 / 11 | 15 / 3 |
| 预测变化样本 | 69 | 18 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 24 | 0 → 3 |
| 概率变化样本 | 82 | 21 |
| 最大概率差的均值 | 0.029313 | 0.031494 |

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
| simple_vote/metrics.json | d16c92d2778f1bb5b3c092982e544c714f496c343776f481e727cf6b96326f94 | 7a4937ef7d1cb374cb6f5adf4ba549aa727e95e428fc5db3d657c55478c67bb7 |
| results/lf_votes.csv | 78804240117ac6ed5ef10fd0af0e78d391f8deeaf4897968ce143a6ede3980d7 | c856ac2b7c18defc3e718bec432d2d0e9c749f49aead7ec41e2d9a1cba75e0ca |
| simple_vote/weak_labels.csv | 05a1860a7f6ba5a0391ca6395e0cafa82e98ef18e05742020deaf18d23471f70 | b5eee569a3ac55663916a69c1afb007fc13028a6f109bcdff22f7a9c6ae79bdf |

</details>
