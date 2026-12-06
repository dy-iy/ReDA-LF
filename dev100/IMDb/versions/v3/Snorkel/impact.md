# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 100 |
| 投票变化样本 | 2009 | 10 |
| LF 覆盖 | 11076 → 11362 | 63 → 65 |
| LF 新增 / 丢失覆盖 | 287 / 1 | 3 / 1 |
| 聚合输出 | 11076 → 11362 | 63 → 65 |
| 新增 / 丢失输出 | 287 / 1 | 3 / 1 |
| 预测变化样本 | 344 | 4 |
| 类别翻转 | 56 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 511 → 580 | 5 → 4 |
| 概率变化样本 | 7783 | 40 |
| 最大概率差的均值 | 0.024302 | 0.029381 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.00% | 61.00% |
| 全量 Macro-F1 | 71.16% | 73.90% |

验证集：修复 3 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 403 | 3 |
| lf_res_pos_nostalgia_enduring | 353 | 3 |
| lf_res_pos_superlative_praise | 1076 | 3 |
| lf_res_neg_faint_praise_letdown | 301 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f56d93ceb59f801d2db80f0f31e3c89de32fbde3a6cdee3bff86d0141cfd1580 | 2b360951a881b206c45cfc6dd21605ca072601b8184f484ccd5ce97dcb218b1d |
| results/lf_votes.csv | 825ea7348cc7e9125e6fe9500eac5f122db983caf7046b26165bdd5df45b9ffd | fd0e1b608fcf1c83277b9b572d07536deea7de41149cd0a171875fc86d75ebdf |
| Snorkel/weak_labels.csv | 4adaa998a37325b2970104a3e87c56032ecce827e8ad97d1b15e6a9107020835 | 6204d0c778048558d4473c52caf2d4d174777371e93480d63d0009089bf0212c |

</details>
