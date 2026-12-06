# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 50 |
| 投票变化样本 | 1977 | 9 |
| LF 覆盖 | 12558 → 12426 | 40 → 41 |
| LF 新增 / 丢失覆盖 | 223 / 355 | 1 / 0 |
| 聚合输出 | 12020 → 11876 | 36 → 39 |
| 新增 / 丢失输出 | 450 / 594 | 3 / 0 |
| 预测变化样本 | 1045 | 3 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 731 → 760 | 5 → 3 |
| 概率变化样本 | 1128 | 4 |
| 最大概率差的均值 | 0.025783 | 0.031667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.00% | 72.00% |
| 全量 Macro-F1 | 76.73% | 80.84% |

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
| simple_vote/metrics.json | c9dfa8af0be0dab411d5b1a49d4d63da1b8da58c0a1e757b88249f3f493877b0 | 6e9bcdde1c539c247780b220386b901696fc45ff6a6475d155bc41d4212b6f72 |
| results/lf_votes.csv | ce7cf3ef222f36778f10fadc6b677df677fabe8c0a2348fde328ec1e6253385f | 765e83f1c50f326a0285efd22a4022fe03110096c5d53465e54cb2e0dd4c1e85 |
| simple_vote/weak_labels.csv | e9a7191aa8931868683562e3ad1c670266f8711bdcf43a255a975eb2ed7c192d | 706071ee993a8383ed3c90d03c1bded8b906f33e3feb3813df9752c499cb1e3e |

</details>
