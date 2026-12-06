# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 50 |
| 投票变化样本 | 1977 | 9 |
| LF 覆盖 | 12558 → 12426 | 40 → 41 |
| LF 新增 / 丢失覆盖 | 223 / 355 | 1 / 0 |
| 聚合输出 | 12558 → 12426 | 40 → 41 |
| 新增 / 丢失输出 | 223 / 355 | 1 / 0 |
| 预测变化样本 | 1003 | 3 |
| 类别翻转 | 425 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 731 → 760 | 5 → 3 |
| 概率变化样本 | 10552 | 36 |
| 最大概率差的均值 | 0.036550 | 0.044332 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.00% | 76.00% |
| 全量 Macro-F1 | 77.77% | 83.53% |

验证集：修复 3 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 84 | 0 |
| lf_new_pat_neg_contrast_downgrade | 889 | 6 |
| lf_pat_neg_disappoint_downplay | 1093 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 147c5fd443c098380743898b24c3628a274ab5e818f5ea6c8e6c33ebe46b90da | 5efcf87eda45ae5db4cc383a2448d12b73921bb4aa17eb2d6c0a136d71200bfb |
| results/lf_votes.csv | ce7cf3ef222f36778f10fadc6b677df677fabe8c0a2348fde328ec1e6253385f | 765e83f1c50f326a0285efd22a4022fe03110096c5d53465e54cb2e0dd4c1e85 |
| Snorkel/weak_labels.csv | 5d50766748f73e19f92f3020f514295fc8872c7515391a928fcfd5b9e96700e1 | 935d8a2d9c6041f571412f1832ffcae3b92aeb7ec954f73e083fd994e77a602c |

</details>
