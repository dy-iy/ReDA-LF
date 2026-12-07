# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 12467 | 1666 |
| LF 覆盖 | 5373 → 14396 | 762 → 1902 |
| LF 新增 / 丢失覆盖 | 9023 / 0 | 1140 / 0 |
| 聚合输出 | 5275 → 14112 | 751 → 1868 |
| 新增 / 丢失输出 | 8977 / 140 | 1136 / 19 |
| 预测变化样本 | 9147 | 1155 |
| 类别翻转 | 30 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 110 → 442 | 11 → 53 |
| 概率变化样本 | 9198 | 1162 |
| 最大概率差的均值 | 0.150329 | 0.151496 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.13% | 44.32% |
| 全量 Macro-F1 | 29.59% | 57.55% |

验证集：修复 1008 · 退化 13 · 新增误标 128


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
| simple_vote/metrics.json | 663630b91c56d1e39589f4680ad5b99a080691bdef94b3d99fafd33596c94bee | e886121d187ef72518a38fa0266aa290f29be4b7f1e4307eaa7086a2ef1cde73 |
| results/lf_votes.csv | 34393926447381486ccd10e0d36242871bf362ba592b2a04d00cdb620f90fcb5 | f00e43ddbbec801a8c750244e773258b6fb7058c72d2de5551af99665713f613 |
| simple_vote/weak_labels.csv | 91d06406978ed685214059cc55506e9a4f7ca97082e178196f139a587e0eabbd | d8b717c0f1511777d1295d6035824d4e987acb1b13d516578fb700e1f766bfae |

</details>
