# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 100 |
| 投票变化样本 | 18873 | 63 |
| LF 覆盖 | 5373 → 19930 | 20 → 65 |
| LF 新增 / 丢失覆盖 | 14557 / 0 | 45 / 0 |
| 聚合输出 | 5275 → 18927 | 20 → 64 |
| 新增 / 丢失输出 | 13934 / 282 | 44 / 0 |
| 预测变化样本 | 14255 | 44 |
| 类别翻转 | 39 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 110 → 1699 | 0 → 4 |
| 概率变化样本 | 14608 | 47 |
| 最大概率差的均值 | 0.234936 | 0.228333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.00% | 51.00% |
| 全量 Macro-F1 | 29.94% | 58.22% |

验证集：修复 32 · 退化 0 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_enthusiasm | 3747 | 15 |
| lf_neg_net_balance | 2718 | 9 |
| lf_neg_verdict_pattern | 3091 | 6 |
| lf_neg_negated_praise | 1110 | 5 |
| lf_pos_net_balance | 14905 | 52 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c62f3f35c0182a009a5f6519ee5497b764a9c3eb4c3965b4896d1050714701e1 | 1e6caea1d6a54d5e3352f016a11f0cc7a0bc9d12cded89fa57680795be376792 |
| results/lf_votes.csv | 1631ba1f4db0862a5b048efd3dbe67d7f228c9746453e105cffc51b1c3dcd121 | b2fd63d8d4043e2c1862e901b9327d4943d32c43516e2fb532c76a8603e9f3ae |
| simple_vote/weak_labels.csv | 181d0eeb5463ba525e3c3852c33877bc05c3c5a78b3046d23e1d691fd845d4de | d79580d295fe045dad27bdfaeee3d86e2216e11253112493bc8a48be631a6bb5 |

</details>
