# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 648 | 77 |
| LF 覆盖 | 464 → 857 | 37 → 89 |
| LF 新增 / 丢失覆盖 | 393 / 0 | 52 / 0 |
| 聚合输出 | 463 → 854 | 37 → 88 |
| 新增 / 丢失输出 | 392 / 1 | 52 / 1 |
| 预测变化样本 | 393 | 53 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 5 | 0 → 1 |
| 概率变化样本 | 394 | 53 |
| 最大概率差的均值 | 0.116548 | 0.220833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 67.50% |
| 全量 Macro-F1 | 45.91% | 76.08% |

验证集：修复 46 · 退化 1 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_affection_eval | 446 | 57 |
| lf_check_creator_selfplug | 122 | 12 |
| lf_personal_media_impact | 85 | 15 |
| lf_repetitive_promo_burst | 16 | 2 |
| lf_imperative_channel_subscribe | 95 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f148bb39a783c83ce07d35569a7cccadf869ccc088dc2cf048524121404c1c39 | 8d8412892e9d1d7255e5d3f1e84615b739d979dee1f4a5874c65cfc2914590e7 |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | 573fefba05deb1ce6f5ad3f9a49efb64b362845457c2a8769de23f6fe0c3d205 |
| simple_vote/weak_labels.csv | be62ffc70dd09a359854369e1eb99dadbdc101b37f941d47faaba53e4af66b2f | 9a2ab5c667ed71b30ce00e85ae7daee9ae5242f51a109ac29eb41e9bd26848cd |

</details>
