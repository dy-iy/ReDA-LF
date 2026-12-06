# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 100 |
| 投票变化样本 | 6679 | 25 |
| LF 覆盖 | 20162 → 21230 | 70 → 77 |
| LF 新增 / 丢失覆盖 | 1154 / 86 | 9 / 2 |
| 聚合输出 | 19304 → 20350 | 69 → 76 |
| 新增 / 丢失输出 | 1560 / 514 | 9 / 2 |
| 预测变化样本 | 2186 | 11 |
| 类别翻转 | 112 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2312 → 2395 | 4 → 4 |
| 概率变化样本 | 3093 | 14 |
| 最大概率差的均值 | 0.037390 | 0.061167 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.00% | 68.00% |
| 全量 Macro-F1 | 69.39% | 77.15% |

验证集：修复 9 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_endorse_balance | 1333 | 5 |
| lf_neg_contrast_resolution | 2345 | 5 |
| lf_neg_final_verdict_pattern | 2682 | 9 |
| lf_neg_dissatisfaction_lex | 2798 | 9 |
| lf_neg_owner_dispute_structural | 466 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9b10986b21a9fa45f160566250f2d24465315798260e0af84e9894acaa99a293 | a428baacf30945d273297653e9fdf4b00acd96427b0a8f7a6508174d587c70b1 |
| results/lf_votes.csv | 8c2d1a44e33bca2e816c2383402fc32202424faea02b4b5b52e285b83af7ba1c | 4152c18a9dfaa24b998610ce06229ffa4143ab648eb23176e31148a6a05a52a6 |
| simple_vote/weak_labels.csv | 6946d3005b836732b5e2857336413aaea38de0c05e5df88e489b696164a30509 | 74b7990a69b3c6e83188eb766f6cc6f8f9a574fb2ec03f885b381c343899ebf5 |

</details>
