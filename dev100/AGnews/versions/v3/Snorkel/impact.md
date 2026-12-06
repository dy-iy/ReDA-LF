# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 100 |
| 投票变化样本 | 7105 | 9 |
| LF 覆盖 | 54427 → 54068 | 67 → 69 |
| LF 新增 / 丢失覆盖 | 1064 / 1423 | 4 / 2 |
| 聚合输出 | 54427 → 54068 | 67 → 69 |
| 新增 / 丢失输出 | 1064 / 1423 | 4 / 2 |
| 预测变化样本 | 2817 | 6 |
| 类别翻转 | 330 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2745 → 2743 | 6 → 6 |
| 概率变化样本 | 39954 | 52 |
| 最大概率差的均值 | 0.019793 | 0.031404 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.00% | 61.00% |
| 全量 Macro-F1 | 66.59% | 70.90% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_earnings | 1792 | 2 |
| lf_technology_science | 2138 | 1 |
| lf_tech_research_science | 1874 | 3 |
| lf_world_official_international | 977 | 1 |
| lf_tech_chip_hardware | 1394 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 564f26e9f51865d49d142d80d5ab2479d16df1d8cf38927073beb2492a1e3d3d | 35cdb22ec53be1dec3fca9936feab3c424d0711dd7275d117cc50c7be0847a44 |
| results/lf_votes.csv | 5140e2ee41d7630636525193e3564a635fe8bb9c4986824da1857b6b75039d65 | b56b90a652c66419243f3315f64a171a73f586ce49a26d39c269d1eeb3bbb1cf |
| Snorkel/weak_labels.csv | b8fd27a875344145a64c6200cc2c04959b36132196ef9c5dea6be7f58f8ad460 | 7b43e5d939b0d1303916c2bddebbed60aba7a52ef5ad1712165e80e6198814cd |

</details>
