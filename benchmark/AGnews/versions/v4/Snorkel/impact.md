# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 8549 | 900 |
| LF 覆盖 | 42585 → 45023 | 5150 → 5469 |
| LF 新增 / 丢失覆盖 | 3385 / 947 | 404 / 85 |
| 聚合输出 | 42585 → 45023 | 5150 → 5469 |
| 新增 / 丢失输出 | 3385 / 947 | 404 / 85 |
| 预测变化样本 | 5195 | 593 |
| 类别翻转 | 863 | 104 |
| 投票未变但聚合预测变化 | 39 | 10 |
| LF 冲突 | 1983 → 2061 | 206 → 215 |
| 概率变化样本 | 45970 | 5554 |
| 最大概率差的均值 | 0.043308 | 0.043019 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.22% | 40.92% |
| 全量 Macro-F1 | 53.48% | 56.19% |

验证集：修复 407 · 退化 84 · 新增误标 100


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_corporate_action | 6875 | 653 |
| lf_sports_roster_moves | 915 | 138 |
| lf_tech_consumer_gadgets | 464 | 64 |
| lf_business_pharma_health | 335 | 57 |
| lf_business_equities_market | 136 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a6735aa1d9ba0579783d2ea17b8cd3adfe6cc54c2a105496ca14584d317b7f0e | 48c95c7463f43c35cffe0b9efa4fedffd76125d08eefd46b7defd26c072f5a84 |
| results/lf_votes.csv | 5ddc559e3d8d4a260f8c9ffe86e8dc54d46fec3b8be878db54a73b5d05c2674f | c96edccb827da6f2e496d3c01579a546ff9718471ec7344b4f9b4dfa37d9e06c |
| Snorkel/weak_labels.csv | fbcc69c5dda11d1835000000083ad390b1511f05dc12e95ec52adaf5e656d501 | a235eb01cc6f830538ea3e14c7b2452d1ef1ef3724e5a6217f483ef4ad0a8a22 |

</details>
