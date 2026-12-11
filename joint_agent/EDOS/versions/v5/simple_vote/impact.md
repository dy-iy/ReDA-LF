# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1199 | 179 |
| LF 覆盖 | 8318 → 8183 | 1200 → 1177 |
| LF 新增 / 丢失覆盖 | 330 / 465 | 48 / 71 |
| 聚合输出 | 8223 → 8070 | 1181 → 1154 |
| 新增 / 丢失输出 | 408 / 561 | 62 / 89 |
| 预测变化样本 | 993 | 153 |
| 类别翻转 | 24 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 113 → 134 | 19 → 27 |
| 概率变化样本 | 1018 | 156 |
| 最大概率差的均值 | 0.036718 | 0.039083 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 50.35% | 48.95% |
| 全量 Macro-F1 | 49.64% | 51.27% |

验证集：修复 28 · 退化 56 · 新增误标 36


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_res_zero_neutral_short_question | 139 | 26 |
| lf_res_zero_casual_banter | 606 | 80 |
| lf_add_violence_slur_target | 409 | 67 |
| lf_add_dehumanize_copula | 73 | 7 |
| lf_add_men_targeted_critique | 20 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f359412b292f10df503f2671358cb69d1e75e2ce27728d2307c7fd7ace8d8f91 | 86b8e6df340471946e22bd889cf9e2f869a3de73b2f1ddabfde97b7795e4529c |
| results/lf_votes.csv | dde69edfcc56e3fa9513bda9e148468037fc2a8b3581286151ebe79dea1de405 | fb9d9794b540e6fadaa9ef8600b0c65c17531012f92537369cdf5a85870fd4c0 |
| simple_vote/weak_labels.csv | 467e64fdcb1f4f306373d64707dde9f865471c42c8fa1e8569cf6f13658723df | 0231f9ee80216ff1103e281893970cbe262794cd7db281e4c7d5d568b33d0b2d |

</details>
