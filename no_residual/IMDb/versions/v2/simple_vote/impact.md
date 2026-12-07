# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6381 | 811 |
| LF 覆盖 | 2815 → 7612 | 337 → 950 |
| LF 新增 / 丢失覆盖 | 4797 / 0 | 613 / 0 |
| 聚合输出 | 2771 → 7464 | 324 → 928 |
| 新增 / 丢失输出 | 4773 / 80 | 615 / 11 |
| 预测变化样本 | 4867 | 626 |
| 类别翻转 | 14 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 234 | 13 → 39 |
| 概率变化样本 | 4905 | 630 |
| 最大概率差的均值 | 0.121879 | 0.124260 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.68% | 33.40% |
| 全量 Macro-F1 | 20.68% | 48.26% |

验证集：修复 544 · 退化 1 · 新增误标 71


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_contrast_tail_verdict | 4130 | 543 |
| lf_neg_verdict_lexicon | 1999 | 262 |
| lf_net_polarity_tail_weight | 1548 | 203 |
| lf_pos_affection_rewatch | 638 | 74 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 214c580283b09988f1e51972bcc8037c0a03f13d05c054b39110d415c40fccea | 63c05cf6b49d8e890f0f73883612e6869599c47bd7f34100eeca3f8916c817b0 |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | 6d44c2ea26abe13c8dfd2636d9b6cdad198dc333f4cd235634198cb523c12c35 |
| simple_vote/weak_labels.csv | 5b194fca1e687d65a15177fd30f3f038d89604534fe7ff0cef1f4bf84630c113 | 6b5c9677c3669ed40c35f758860d595390b17bd45a026e81369e589b6b6cf4c9 |

</details>
