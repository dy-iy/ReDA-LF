# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 1757 | 234 |
| LF 覆盖 | 15246 → 15338 | 1940 → 1943 |
| LF 新增 / 丢失覆盖 | 95 / 3 | 3 / 0 |
| 聚合输出 | 15246 → 15338 | 1940 → 1943 |
| 新增 / 丢失输出 | 95 / 3 | 3 / 0 |
| 预测变化样本 | 119 | 7 |
| 类别翻转 | 21 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2095 → 2259 | 267 → 286 |
| 概率变化样本 | 7233 | 908 |
| 最大概率差的均值 | 0.003853 | 0.003841 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.80% | 66.08% |
| 全量 Macro-F1 | 73.88% | 74.15% |

验证集：修复 7 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_contrast_conclusion | 934 | 139 |
| lf_neg_craft_criticism | 371 | 48 |
| lf_pos_rewatch_enduring | 214 | 26 |
| lf_pos_understatement | 430 | 46 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c8c6c96cb335f5d25a810b6c85f8d3b8c111525cdd2865e1c919be9448ef509d | 95fa3207609628cd49c0e6fd208bb2cc08a7579148411ee82c1f503bcedc6e97 |
| results/lf_votes.csv | 35feb825d8e36f7150309ee5d373f5e8662f2fa31870d94ac404e6ac0179c023 | f93d3dba2435e09da4b11228211753904fd1b84a6432e314db1454d6d55e2d6c |
| Snorkel/weak_labels.csv | 179f8b89452c24fd9bb27a07f1d7616731472c2e55098b79e7e808ada537484c | 73bfbedfd271afed64ce2415ab72929a38dbe978316f888c833047e6dc5b7281 |

</details>
