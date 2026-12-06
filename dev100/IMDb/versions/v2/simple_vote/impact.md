# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 100 |
| 投票变化样本 | 10614 | 58 |
| LF 覆盖 | 2815 → 11076 | 20 → 63 |
| LF 新增 / 丢失覆盖 | 8261 / 0 | 43 / 0 |
| 聚合输出 | 2771 → 10763 | 18 → 63 |
| 新增 / 丢失输出 | 8074 / 82 | 45 / 0 |
| 预测变化样本 | 8162 | 45 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 511 | 2 → 5 |
| 概率变化样本 | 8270 | 47 |
| 最大概率差的均值 | 0.204399 | 0.221667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 16.00% | 58.00% |
| 全量 Macro-F1 | 27.03% | 71.16% |

验证集：修复 42 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_res_neg_net_lexicon | 2249 | 17 |
| lf_res_pos_net_lexicon | 6104 | 25 |
| lf_res_neg_concession_verdict | 1475 | 12 |
| lf_res_pos_worth_endorse | 2646 | 14 |
| lf_res_neg_potential_waste | 1228 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 7c92b75d00dad0465895ef292c5fb44eabcf360202ca6427eefb0fb29acea5f4 | 471ab0fe7ba7c4f30c0de67c4ad8fbe9b7eaf7487606bd16b267ab283bcc4d40 |
| results/lf_votes.csv | 1ad14e6a112e069cdea30479d0471fd48406cf54536ee9164bee9e5c569a3081 | 825ea7348cc7e9125e6fe9500eac5f122db983caf7046b26165bdd5df45b9ffd |
| simple_vote/weak_labels.csv | 57406dc7e185db107ed573db9f5bf394cab0184ae24926cc0ad3a7c4e7462bc8 | 2736020da0f97701e7d8217a89a499696204c6d9727072232913a54578021053 |

</details>
