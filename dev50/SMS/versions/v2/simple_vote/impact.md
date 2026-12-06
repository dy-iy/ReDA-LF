# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 50 |
| 投票变化样本 | 2112 | 27 |
| LF 覆盖 | 266 → 2173 | 3 → 27 |
| LF 新增 / 丢失覆盖 | 1907 / 0 | 24 / 0 |
| 聚合输出 | 266 → 2167 | 3 → 27 |
| 新增 / 丢失输出 | 1904 / 3 | 24 / 0 |
| 预测变化样本 | 1909 | 24 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 10 | 0 → 0 |
| 概率变化样本 | 1910 | 24 |
| 最大概率差的均值 | 0.208889 | 0.240000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 6.00% | 54.00% |
| 全量 Macro-F1 | 27.22% | 82.31% |

验证集：修复 24 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_cta | 362 | 6 |
| lf_casual_net | 1539 | 17 |
| lf_personal_feedback | 940 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0bce21f64589d8fcafea07fe041ff45a71fa70a99ed52508900eb5f6c2c4317b | 93eb62118e82961852008b1bc2257c497683028aefe41d0ed77e35bace571de9 |
| results/lf_votes.csv | c0fbd11c1f3c95746c4e11c0382cb20ff86ed60af9aabfbf26b2f4be2b347b43 | e31af070968c6b3be9a456e79198fdb6174c820f7bb70bce390a1f990d15cfa0 |
| simple_vote/weak_labels.csv | cc156b4ce5760d9e812a99c864c9c2810527344e2eff489342db181fa464e48f | bbf90db610694a9bbec40110a3dbf5a313b2c478e6c034771e2289cfad8d1349 |

</details>
