# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 50 |
| 投票变化样本 | 5504 | 17 |
| LF 覆盖 | 12426 → 13709 | 41 → 46 |
| LF 新增 / 丢失覆盖 | 2080 / 797 | 5 / 0 |
| 聚合输出 | 11876 → 13251 | 39 → 45 |
| 新增 / 丢失输出 | 2280 / 905 | 7 / 1 |
| 预测变化样本 | 3425 | 9 |
| 类别翻转 | 240 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 760 → 590 | 3 → 3 |
| 概率变化样本 | 3555 | 10 |
| 最大概率差的均值 | 0.092272 | 0.093333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 72.00% | 84.00% |
| 全量 Macro-F1 | 80.84% | 88.28% |

验证集：修复 6 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 73 | 1 |
| lf_struct_final_sentence_verdict | 5000 | 15 |
| lf_pat_neg_waste_time_money | 838 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6e9bcdde1c539c247780b220386b901696fc45ff6a6475d155bc41d4212b6f72 | a43cfdda8982083123c189053f3e0b856f32f6f813b297bfa3a60fc65d165331 |
| results/lf_votes.csv | 765e83f1c50f326a0285efd22a4022fe03110096c5d53465e54cb2e0dd4c1e85 | 36df43678850f558690a1aff7d19a1ff6191aca697f8f6f33654a99a5ea27fc5 |
| simple_vote/weak_labels.csv | 706071ee993a8383ed3c90d03c1bded8b906f33e3feb3813df9752c499cb1e3e | 0abfde4cd913093661c90c5bc9bdc8c09bbe9ea249084e01f498707aea77e8f6 |

</details>
