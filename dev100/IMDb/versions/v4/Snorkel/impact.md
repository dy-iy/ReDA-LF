# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 100 |
| 投票变化样本 | 6133 | 33 |
| LF 覆盖 | 11362 → 12490 | 65 → 73 |
| LF 新增 / 丢失覆盖 | 1216 / 88 | 8 / 0 |
| 聚合输出 | 11362 → 12490 | 65 → 73 |
| 新增 / 丢失输出 | 1216 / 88 | 8 / 0 |
| 预测变化样本 | 1573 | 9 |
| 类别翻转 | 269 | 1 |
| 投票未变但聚合预测变化 | 6 | 0 |
| LF 冲突 | 580 → 840 | 4 → 6 |
| 概率变化样本 | 10231 | 58 |
| 最大概率差的均值 | 0.063965 | 0.058553 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.00% | 70.00% |
| 全量 Macro-F1 | 73.90% | 80.91% |

验证集：修复 9 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_res_pos_net_lexicon | 244 | 3 |
| lf_res_neg_letdown_tail | 2439 | 13 |
| lf_res_pos_craft_passion_tail | 3277 | 15 |
| lf_res_neg_pretension_substance | 181 | 1 |
| lf_res_neg_adaption_letdown | 312 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2b360951a881b206c45cfc6dd21605ca072601b8184f484ccd5ce97dcb218b1d | 44621f2a6371f8fdc88d64fe69f5677859366e6202f3a13b2f9ff73e337df64b |
| results/lf_votes.csv | fd0e1b608fcf1c83277b9b572d07536deea7de41149cd0a171875fc86d75ebdf | e6f4bd2ccd68f075e74cc27bee23c573f69fbc41f9983ba3adbd91ebc05f8e53 |
| Snorkel/weak_labels.csv | 6204d0c778048558d4473c52caf2d4d174777371e93480d63d0009089bf0212c | 07649cbf11a1962e8e244613141802b714c82b424d8c2d15e29328526798dcab |

</details>
