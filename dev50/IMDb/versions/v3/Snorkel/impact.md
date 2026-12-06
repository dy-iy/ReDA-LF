# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 50 |
| 投票变化样本 | 3718 | 12 |
| LF 覆盖 | 11938 → 12558 | 33 → 40 |
| LF 新增 / 丢失覆盖 | 1097 / 477 | 7 / 0 |
| 聚合输出 | 11938 → 12558 | 33 → 40 |
| 新增 / 丢失输出 | 1097 / 477 | 7 / 0 |
| 预测变化样本 | 2007 | 9 |
| 类别翻转 | 433 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 380 → 731 | 3 → 5 |
| 概率变化样本 | 10893 | 33 |
| 最大概率差的均值 | 0.047320 | 0.098997 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 62.00% | 70.00% |
| 全量 Macro-F1 | 73.74% | 77.77% |

验证集：修复 6 · 退化 2 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_struct_final_sentence_verdict | 1386 | 1 |
| lf_new_pat_neg_contrast_downgrade | 1924 | 10 |
| lf_new_pat_neg_avoid_recommend | 961 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f4005322c09870b82f7a5e3f5b13eef9c9ce650f18167ca514c685aa5609de16 | 147c5fd443c098380743898b24c3628a274ab5e818f5ea6c8e6c33ebe46b90da |
| results/lf_votes.csv | 331a7d43829e2d6a492a597ff20ae11bed4fb48958b4a7cdddb98e7765518433 | ce7cf3ef222f36778f10fadc6b677df677fabe8c0a2348fde328ec1e6253385f |
| Snorkel/weak_labels.csv | 9ac3ac53c3498766970c98f7103962f3f55d0dd27afbcae050ec7bc7d1e3fc0b | 5d50766748f73e19f92f3020f514295fc8872c7515391a928fcfd5b9e96700e1 |

</details>
