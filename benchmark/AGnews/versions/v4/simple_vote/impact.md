# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 8549 | 900 |
| LF 覆盖 | 42585 → 45023 | 5150 → 5469 |
| LF 新增 / 丢失覆盖 | 3385 / 947 | 404 / 85 |
| 聚合输出 | 41190 → 43621 | 4997 → 5318 |
| 新增 / 丢失输出 | 3972 / 1541 | 466 / 145 |
| 预测变化样本 | 5538 | 619 |
| 类别翻转 | 25 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1983 → 2061 | 206 → 215 |
| 概率变化样本 | 5851 | 650 |
| 最大概率差的均值 | 0.040249 | 0.036296 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.53% | 40.17% |
| 全量 Macro-F1 | 52.94% | 55.65% |

验证集：修复 396 · 退化 80 · 新增误标 78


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
| simple_vote/metrics.json | c1a11d90181837004a5d7b8b08226719fa70afa348770850ba313d6e3a3ff124 | c33cc8ba74c95f51cdfe923a307821ab52d64bdc26fb1128a565e602474999ee |
| results/lf_votes.csv | 5ddc559e3d8d4a260f8c9ffe86e8dc54d46fec3b8be878db54a73b5d05c2674f | c96edccb827da6f2e496d3c01579a546ff9718471ec7344b4f9b4dfa37d9e06c |
| simple_vote/weak_labels.csv | 8c1c2d93a79c4ecb04427d635d67fc1565d4a9000277f6627e03cc87cdf542d4 | b8715de59924c4383a95d6012c314501e11672b609cf031ac25dfb1f59382cea |

</details>
