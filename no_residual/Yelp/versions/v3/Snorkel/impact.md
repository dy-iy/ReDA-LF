# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 7490 | 997 |
| LF 覆盖 | 14396 → 16985 | 1902 → 2233 |
| LF 新增 / 丢失覆盖 | 2665 / 76 | 340 / 9 |
| 聚合输出 | 14396 → 16985 | 1902 → 2233 |
| 新增 / 丢失输出 | 2665 / 76 | 340 / 9 |
| 预测变化样本 | 2936 | 370 |
| 类别翻转 | 195 | 21 |
| 投票未变但聚合预测变化 | 12 | 0 |
| LF 冲突 | 442 → 1028 | 53 → 110 |
| 概率变化样本 | 9622 | 1199 |
| 最大概率差的均值 | 0.047603 | 0.046967 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.18% | 52.76% |
| 全量 Macro-F1 | 56.92% | 65.73% |

验证集：修复 331 · 退化 5 · 新增误标 30


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_overall_tail_balance | 286 | 39 |
| lf_neg_decline_comparison | 2311 | 277 |
| lf_pos_short_praise_balance | 2441 | 368 |
| lf_neg_consumer_directive | 1963 | 241 |
| lf_neg_mild_quality_balance | 1615 | 220 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 66f82263c74324b70aaa39ab8cbf73f52893307b72e6b34c476371a2f9338510 | a17b5435b5b27d65fe324666d194eb2d76a639c349f8c92fa88f5a126cc6bce8 |
| results/lf_votes.csv | f00e43ddbbec801a8c750244e773258b6fb7058c72d2de5551af99665713f613 | 7137c56bde8567a390cdd6aa8585c6d9194fe347c1089b41a128defd5d8af1c6 |
| Snorkel/weak_labels.csv | a3161a85f7a8fe9f80393be2455d6315070cf2dbabf17f66d90ad0f3fb2a90af | f10209661a47fb2063a0a42729735d0ab179d7d29a6a7446bce6b63d372457b1 |

</details>
