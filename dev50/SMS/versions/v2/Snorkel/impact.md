# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 50 |
| 投票变化样本 | 2112 | 27 |
| LF 覆盖 | 266 → 2173 | 3 → 27 |
| LF 新增 / 丢失覆盖 | 1907 / 0 | 24 / 0 |
| 聚合输出 | 266 → 2173 | 3 → 27 |
| 新增 / 丢失输出 | 1907 / 0 | 24 / 0 |
| 预测变化样本 | 2075 | 26 |
| 类别翻转 | 168 | 2 |
| 投票未变但聚合预测变化 | 39 | 0 |
| LF 冲突 | 0 → 10 | 0 → 0 |
| 概率变化样本 | 2173 | 27 |
| 最大概率差的均值 | 0.083920 | 0.102621 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.00% | 46.00% |
| 全量 Macro-F1 | 2.13% | 55.43% |

验证集：修复 22 · 退化 0 · 新增误标 4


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
| Snorkel/metrics.json | 5d8900b29bfe2a4a004bbf8060db99155029b59216bcfef6bb8e4677e749ca55 | 8eb8f6a8b908ca2cbc436a5a9e82ca4cbff6151dba32d64b1d9492c5637e8c9a |
| results/lf_votes.csv | c0fbd11c1f3c95746c4e11c0382cb20ff86ed60af9aabfbf26b2f4be2b347b43 | e31af070968c6b3be9a456e79198fdb6174c820f7bb70bce390a1f990d15cfa0 |
| Snorkel/weak_labels.csv | b38a40ae61eacefb04eeed4172cfe647d1bcde7446eb7c0f410ae35835c8e2d8 | 43d3d3326f8c365efe74eda38c2e310a59cd1ec7ebe0bc9f22a180973dc4eddd |

</details>
