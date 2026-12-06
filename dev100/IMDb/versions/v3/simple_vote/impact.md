# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 100 |
| 投票变化样本 | 2009 | 10 |
| LF 覆盖 | 11076 → 11362 | 63 → 65 |
| LF 新增 / 丢失覆盖 | 287 / 1 | 3 / 1 |
| 聚合输出 | 10763 → 11026 | 63 → 65 |
| 新增 / 丢失输出 | 348 / 85 | 3 / 1 |
| 预测变化样本 | 433 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 511 → 580 | 5 → 4 |
| 概率变化样本 | 480 | 5 |
| 最大概率差的均值 | 0.009920 | 0.022500 |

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
| simple_vote/metrics.json | 471ab0fe7ba7c4f30c0de67c4ad8fbe9b7eaf7487606bd16b267ab283bcc4d40 | dc5eac0b75df1a01722f9f0c1dcb1de9c93d5e6a6668d1a1cb8f74928e28698b |
| results/lf_votes.csv | 825ea7348cc7e9125e6fe9500eac5f122db983caf7046b26165bdd5df45b9ffd | fd0e1b608fcf1c83277b9b572d07536deea7de41149cd0a171875fc86d75ebdf |
| simple_vote/weak_labels.csv | 2736020da0f97701e7d8217a89a499696204c6d9727072232913a54578021053 | 49717d629c4dc3fc22cad803e476214e35fec914fa05f327d77cb3602924b844 |

</details>
