# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 12467 | 1666 |
| LF 覆盖 | 5373 → 14396 | 762 → 1902 |
| LF 新增 / 丢失覆盖 | 9023 / 0 | 1140 / 0 |
| 聚合输出 | 5373 → 14396 | 762 → 1902 |
| 新增 / 丢失输出 | 9023 / 0 | 1140 / 0 |
| 预测变化样本 | 9163 | 1160 |
| 类别翻转 | 140 | 20 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 110 → 442 | 11 → 53 |
| 概率变化样本 | 14396 | 1902 |
| 最大概率差的均值 | 0.188238 | 0.196595 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.16% | 44.18% |
| 全量 Macro-F1 | 29.55% | 56.92% |

验证集：修复 1006 · 退化 17 · 新增误标 154


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_overall_tail_balance | 7794 | 1063 |
| lf_neg_strong_complaint_balance | 2612 | 316 |
| lf_neg_food_service_failure | 1664 | 217 |
| lf_pos_enthusiastic_recommendation | 3931 | 590 |
| lf_neg_rhetorical_warning | 646 | 76 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fcffa1b419d04729ac3eb29ae6013c25d12bd2664ef07f486b2e4d0ea271b79d | 66f82263c74324b70aaa39ab8cbf73f52893307b72e6b34c476371a2f9338510 |
| results/lf_votes.csv | 34393926447381486ccd10e0d36242871bf362ba592b2a04d00cdb620f90fcb5 | f00e43ddbbec801a8c750244e773258b6fb7058c72d2de5551af99665713f613 |
| Snorkel/weak_labels.csv | 22130cbb532df34085eb70cc6ba25ca8a885d584bcd4d0f1ee9cb694a29f75bd | a3161a85f7a8fe9f80393be2455d6315070cf2dbabf17f66d90ad0f3fb2a90af |

</details>
