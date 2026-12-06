# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 200 |
| 投票变化样本 | 5205 | 48 |
| LF 覆盖 | 21095 → 21460 | 146 → 152 |
| LF 新增 / 丢失覆盖 | 640 / 275 | 8 / 2 |
| 聚合输出 | 20400 → 20778 | 143 → 149 |
| 新增 / 丢失输出 | 807 / 429 | 8 / 2 |
| 预测变化样本 | 1244 | 10 |
| 类别翻转 | 8 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1184 → 1316 | 6 → 6 |
| 概率变化样本 | 1494 | 13 |
| 最大概率差的均值 | 0.020988 | 0.028583 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.50% | 70.00% |
| 全量 Macro-F1 | 77.34% | 80.07% |

验证集：修复 7 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_praise_lexicon | 578 | 5 |
| lf_neg_tail_contrast_net | 2773 | 24 |
| lf_pos_value_price_balance | 1651 | 17 |
| lf_neg_ownership_decline | 217 | 2 |
| lf_neg_business_closure_state | 247 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | eba6437574e22098bc14ef884a7e70275c0438c40d198c19b5d4dc2d37412bcd | c3c522e56a06f88e920027c2bfb13c1406b541a2c6b1a347e69d145c9a2172dc |
| results/lf_votes.csv | 228ffc72f8952904fe867f6ca2c71a327c4801383826f7b7d582396f0a5127a8 | ffc1d32ad452dee299a7bb55d0c9e8e9fc4e99021b71fd444e6373228c4e9cd8 |
| simple_vote/weak_labels.csv | 46bd81ba7dfa6182131c20d0b3be6555cce1725df361e34ce532c0dca4255013 | 94bfe85c203b84305c9df55b8168a9f4d03ce80522aa3cded0608fa7a326a05b |

</details>
