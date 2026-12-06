# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 200 |
| 投票变化样本 | 2322 | 103 |
| LF 覆盖 | 266 → 2477 | 12 → 110 |
| LF 新增 / 丢失覆盖 | 2211 / 0 | 98 / 0 |
| 聚合输出 | 266 → 2436 | 12 → 109 |
| 新增 / 丢失输出 | 2173 / 3 | 97 / 0 |
| 预测变化样本 | 2176 | 97 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 41 | 0 → 1 |
| 概率变化样本 | 2176 | 97 |
| 最大概率差的均值 | 0.238022 | 0.242500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 6.00% | 54.50% |
| 全量 Macro-F1 | 22.08% | 76.31% |

验证集：修复 97 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_premium_rate | 272 | 15 |
| lf_ham_conversational_short | 2013 | 85 |
| lf_ham_placeholder_chat | 157 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4153c8f5ef3433e66f00493b914273b7c8ea4591f0c6c611de20748a90ff15ba | f8ea8bd1d17797b8912ea16861d6f3547402ad2e6e95d539b123f7d6724c4452 |
| results/lf_votes.csv | 877372e15adf60d4c7c992d8ffa135f6486bce7264588e2edb84196a94195153 | 0baa3a20e0e8b77a7d3fd52f636f643174749a36a21ef7e3ef9d649e16023762 |
| simple_vote/weak_labels.csv | d9c7e884bb8af00e1934234e7e720320b7c5dddf838577cac4f3cf0ecf3fdfaf | f080099d9050d6d373fc34cd109b5795a41f7afcab68f44c9a456c0d7578e5ac |

</details>
