# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 50 |
| 投票变化样本 | 24565 | 25 |
| LF 覆盖 | 30003 → 40804 | 19 → 31 |
| LF 新增 / 丢失覆盖 | 11406 / 605 | 13 / 1 |
| 聚合输出 | 29241 → 39584 | 19 → 31 |
| 新增 / 丢失输出 | 11651 / 1308 | 13 / 1 |
| 预测变化样本 | 12974 | 14 |
| 类别翻转 | 15 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 779 → 1503 | 0 → 0 |
| 概率变化样本 | 13153 | 14 |
| 最大概率差的均值 | 0.098710 | 0.210000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.00% | 58.00% |
| 全量 Macro-F1 | 48.70% | 70.92% |

验证集：修复 12 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_earnings | 1792 | 2 |
| lf_sports_league_role | 3761 | 6 |
| lf_business_market_lexicon | 6591 | 6 |
| lf_sci_research_lexicon | 4985 | 4 |
| lf_world_diplomacy_lexicon | 8669 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a64d85c0a0b1fac89fc1ac8082f8ee4e4f0804691809dd3f02196231cefb5927 | a6d86b41789452d7a9489207d57520ef62d8da2563fa91ee3c896bf36141dbc8 |
| results/lf_votes.csv | b8cfc48fcceca733eba11b6f18fba4e0681cd73765c3157e3ff6248eb873f136 | 33f0646528d626135526045d859e3860d5e1f44d26d293cf366b74bd2fa497ce |
| simple_vote/weak_labels.csv | 0837f276d9d457a7b0abc53d041ef27a4c9b4e74dbc2dce4218bdd7f9072a466 | 6421f713c20fdb771652b13bb13ae442b305c4bb431a13e1aee229f66ed25b58 |

</details>
