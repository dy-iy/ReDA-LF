# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 325 | 48 |
| LF 覆盖 | 3456 → 3491 | 373 → 380 |
| LF 新增 / 丢失覆盖 | 35 / 0 | 7 / 0 |
| 聚合输出 | 3446 → 3479 | 372 → 378 |
| 新增 / 丢失输出 | 35 / 2 | 7 / 1 |
| 预测变化样本 | 37 | 8 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 12 → 14 | 1 → 2 |
| 概率变化样本 | 37 | 8 |
| 最大概率差的均值 | 0.004047 | 0.008000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 73.80% | 75.20% |
| 全量 Macro-F1 | 87.92% | 88.51% |

验证集：修复 7 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_promo_disclaimer | 69 | 14 |
| lf_ham_social_plan | 158 | 18 |
| lf_ham_reminder_request | 127 | 19 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 817d8fde6f44498eb8ab450d5dcec1321bf6209367afd466df3740c8ce5ec270 | 7a890ccc0a6a6f307c617838d2b1a82a9af708970d1cb3f1180a45a980ef344f |
| results/lf_votes.csv | 30d8333f2346c7163b98d1af4379fb8d8accaee3dac0bb79c1bb0aa2e9ccb4d9 | 74cc8e98a7ac41e1b8edf4a11a4133d533a3fd16c5e41b9701012590368a8888 |
| simple_vote/weak_labels.csv | 7d12f2ef150111c94f530dbfd3657c08b4101ac48f771c4dbbb09301301bc341 | fce101220c2984596ac0bf446be4fa1bbd4d7e131fcde24947c0ea590a54996e |

</details>
