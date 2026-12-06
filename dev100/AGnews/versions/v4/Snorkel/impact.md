# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 100 |
| 投票变化样本 | 5492 | 11 |
| LF 覆盖 | 54068 → 55781 | 69 → 73 |
| LF 新增 / 丢失覆盖 | 1962 / 249 | 6 / 2 |
| 聚合输出 | 54068 → 55781 | 69 → 73 |
| 新增 / 丢失输出 | 1962 / 249 | 6 / 2 |
| 预测变化样本 | 2339 | 8 |
| 类别翻转 | 128 | 0 |
| 投票未变但聚合预测变化 | 3 | 0 |
| LF 冲突 | 2743 → 2412 | 6 → 4 |
| 概率变化样本 | 43238 | 61 |
| 最大概率差的均值 | 0.019263 | 0.053106 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.00% | 67.00% |
| 全量 Macro-F1 | 70.90% | 76.79% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_match_lexicon | 918 | 4 |
| lf_biz_ownership_sale | 1031 | 3 |
| lf_world_law_enforcement | 2134 | 2 |
| lf_tech_space_science | 1208 | 1 |
| lf_biz_manufacturing_ops | 218 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 35cdb22ec53be1dec3fca9936feab3c424d0711dd7275d117cc50c7be0847a44 | cfc386d55ef1153d0203d8fa9be28b61ec32344bf108cb5fd9ede6a62a39e10d |
| results/lf_votes.csv | b56b90a652c66419243f3315f64a171a73f586ce49a26d39c269d1eeb3bbb1cf | 175c2e799f5abff5c9834e3108ec60dbb8be4ade75dcb406dd32ddd4c34fa0a8 |
| Snorkel/weak_labels.csv | 7b43e5d939b0d1303916c2bddebbed60aba7a52ef5ad1712165e80e6198814cd | 6b7d7de832921262b7c8bacc52a9c0538aab50a0f440691f0b6996a30addcee6 |

</details>
