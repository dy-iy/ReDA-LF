# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 564 | 53 |
| LF 覆盖 | 464 → 815 | 37 → 68 |
| LF 新增 / 丢失覆盖 | 351 / 0 | 31 / 0 |
| 聚合输出 | 463 → 813 | 37 → 66 |
| 新增 / 丢失输出 | 352 / 2 | 31 / 2 |
| 预测变化样本 | 354 | 33 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 5 | 0 → 3 |
| 概率变化样本 | 356 | 34 |
| 最大概率差的均值 | 0.105130 | 0.140278 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 53.33% |
| 全量 Macro-F1 | 45.91% | 68.01% |

验证集：修复 30 · 退化 2 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_affection_balance | 328 | 39 |
| lf_spam_share_boilerplate | 198 | 10 |
| lf_spam_repetition_flood | 36 | 5 |
| lf_ham_personal_feeling | 86 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f148bb39a783c83ce07d35569a7cccadf869ccc088dc2cf048524121404c1c39 | 6aaf9046d023710180bdbbcc51b32ca5380cf79f67c01ec3b2bda2258acd644e |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | 1ca77c989a8192faf38baf83f3a41f8e44dc4f249f951ac81e5f4a8ed8846b01 |
| simple_vote/weak_labels.csv | be62ffc70dd09a359854369e1eb99dadbdc101b37f941d47faaba53e4af66b2f | 3490cb0f8eb0b7bae32c226cf8472407a6ae3c5f1ea4c1ac54b76c1e694d009c |

</details>
