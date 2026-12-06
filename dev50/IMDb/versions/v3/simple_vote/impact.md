# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 50 |
| 投票变化样本 | 3718 | 12 |
| LF 覆盖 | 11938 → 12558 | 33 → 40 |
| LF 新增 / 丢失覆盖 | 1097 / 477 | 7 / 0 |
| 聚合输出 | 11659 → 12020 | 31 → 36 |
| 新增 / 丢失输出 | 1185 / 824 | 7 / 2 |
| 预测变化样本 | 2099 | 9 |
| 类别翻转 | 90 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 380 → 731 | 3 → 5 |
| 概率变化样本 | 2199 | 9 |
| 最大概率差的均值 | 0.054469 | 0.090000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.00% | 66.00% |
| 全量 Macro-F1 | 69.88% | 76.73% |

验证集：修复 6 · 退化 2 · 新增误标 1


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
| simple_vote/metrics.json | 5e6dfe930f046ef0f08ad80da0ed25364f9574fb678dbc215d8bdbc46d09b014 | c9dfa8af0be0dab411d5b1a49d4d63da1b8da58c0a1e757b88249f3f493877b0 |
| results/lf_votes.csv | 331a7d43829e2d6a492a597ff20ae11bed4fb48958b4a7cdddb98e7765518433 | ce7cf3ef222f36778f10fadc6b677df677fabe8c0a2348fde328ec1e6253385f |
| simple_vote/weak_labels.csv | cd53916f82113307957b06946c1d98c31636aa13123fc88b15de9189e3eb7fd8 | e9a7191aa8931868683562e3ad1c670266f8711bdcf43a255a975eb2ed7c192d |

</details>
