# v3 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 942 | 71 |
| LF 覆盖 | 1286 → 1482 | 117 → 119 |
| LF 新增 / 丢失覆盖 | 196 / 0 | 2 / 0 |
| 聚合输出 | 1283 → 1480 | 117 → 119 |
| 新增 / 丢失输出 | 197 / 0 | 2 / 0 |
| 预测变化样本 | 197 | 2 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 6 | 0 → 0 |
| 概率变化样本 | 198 | 2 |
| 最大概率差的均值 | 0.058274 | 0.008333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 97.50% | 99.17% |
| 全量 Macro-F1 | 98.70% | 99.55% |

验证集：修复 2 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_repetitive_copy_paste_spam | 1 | 3 |
| lf_clean_discussion_ham | 734 | 59 |
| lf_channel_begging_spam | 207 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3f4a624531ebfcda966744838838df8bb6b1d00475a029c5a3e4054c4436e48a | af1cd6ac7d5f2a5e12f81708f27d1eeba835c9b9800ccd557caa14b8a9feab92 |
| results/lf_votes.csv | 26300cb5c794879dfbba5d418892154332a4b141e74ae46e04421f2186faa452 | d1840f8bb156bd4419ad09b8e6943ea4a3ffec358a433d45e17ee6924b017706 |
| simple_vote/weak_labels.csv | 0056d45a858b41f0689daa494cd6271edacfa84763e80427528c374dafefad72 | f1bdf686d176f04bd0497d5a1cc320892cc3371a4c258254c349a918b0239d9b |

</details>
