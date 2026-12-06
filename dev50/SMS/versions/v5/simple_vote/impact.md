# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 50 |
| 投票变化样本 | 1191 | 17 |
| LF 覆盖 | 3111 → 3480 | 44 → 48 |
| LF 新增 / 丢失覆盖 | 369 / 0 | 4 / 0 |
| 聚合输出 | 3089 → 3456 | 44 → 48 |
| 新增 / 丢失输出 | 369 / 2 | 4 / 0 |
| 预测变化样本 | 371 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 33 → 35 | 0 → 0 |
| 概率变化样本 | 371 | 4 |
| 最大概率差的均值 | 0.040582 | 0.040000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 88.00% | 96.00% |
| 全量 Macro-F1 | 96.34% | 98.84% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_dravidian_chat | 124 | 3 |
| lf_ham_emoticon_light | 182 | 4 |
| lf_ham_casual_marker_short | 1012 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c2878179b8069a4446a95c34913144d5945a2a882fcaa92675c01a8bc73d7e69 | 068fcd4ecd91ae43a8b0fcfe7a4b338ba26947e275e5966d2e3658e8120a524c |
| results/lf_votes.csv | 2aaaac795b266c567ac7e107425dd7a2d2ebce179ebfcbc897ca52c6825fec89 | d1fde94ead83afe60d3bd21d12f04ae381c0b1b98ac761ab272511465275904e |
| simple_vote/weak_labels.csv | 0949c4c3585bd511b4deac6e7ce68c1a6d1c85f074e2a00adb4ef1afef9dce6f | 4874140cf3ec7b7ffc3787a8cf5e55d42f27745d8e0d9281fe00670ac0be6308 |

</details>
