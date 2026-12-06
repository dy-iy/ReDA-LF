# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 200 |
| 投票变化样本 | 5205 | 48 |
| LF 覆盖 | 21095 → 21460 | 146 → 152 |
| LF 新增 / 丢失覆盖 | 640 / 275 | 8 / 2 |
| 聚合输出 | 21095 → 21460 | 146 → 152 |
| 新增 / 丢失输出 | 640 / 275 | 8 / 2 |
| 预测变化样本 | 969 | 10 |
| 类别翻转 | 54 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1184 → 1316 | 6 → 6 |
| 概率变化样本 | 14176 | 103 |
| 最大概率差的均值 | 0.018484 | 0.025319 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.00% | 70.50% |
| 全量 Macro-F1 | 77.27% | 79.96% |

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
| Snorkel/metrics.json | daf5d228ab6918da4a2bede8c84169c98a44b6512de356501085f40ce74254d6 | bb9da61df403ba139073c95eba65f86721c3846100cdef8265ff49a98afbecbf |
| results/lf_votes.csv | 228ffc72f8952904fe867f6ca2c71a327c4801383826f7b7d582396f0a5127a8 | ffc1d32ad452dee299a7bb55d0c9e8e9fc4e99021b71fd444e6373228c4e9cd8 |
| Snorkel/weak_labels.csv | 033ea04df05df851e7359441aa7ce24c04e0b3ea87c2ae4907aced54639abad1 | cc5496e86672640fbc5a661d133a1664bbc0918be921124c906ca90f6a045748 |

</details>
