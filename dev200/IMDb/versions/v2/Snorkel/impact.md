# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 200 |
| 投票变化样本 | 7865 | 80 |
| LF 覆盖 | 2815 → 8891 | 39 → 97 |
| LF 新增 / 丢失覆盖 | 6076 / 0 | 58 / 0 |
| 聚合输出 | 2815 → 8891 | 39 → 97 |
| 新增 / 丢失输出 | 6076 / 0 | 58 / 0 |
| 预测变化样本 | 6172 | 61 |
| 类别翻转 | 96 | 3 |
| 投票未变但聚合预测变化 | 15 | 2 |
| LF 冲突 | 46 → 210 | 2 → 4 |
| 概率变化样本 | 8891 | 97 |
| 最大概率差的均值 | 0.190161 | 0.201677 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.00% | 41.50% |
| 全量 Macro-F1 | 30.13% | 55.65% |

验证集：修复 50 · 退化 3 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_netpolarity_tail | 4752 | 43 |
| lf_neg_netpolarity_tail | 1523 | 19 |
| lf_contrast_last_clause | 1919 | 18 |
| lf_neg_skip_verdict | 614 | 10 |
| lf_pos_strong_endorse | 1414 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 27fde9f6d075b6304454d4dbb2a839f354ff78ae4b10e93195d47acb3292890f | 8d6bd7b480c74b2775b77d361c359ce2d14d3322f1136defa5357e819d6e4ca0 |
| results/lf_votes.csv | 9d87678e5ed6f044e8c7a2e74877d2cfae409b10dcd40dee2d583709a8355613 | 3cc1432e15135ef1880d546df3766d6ceb57297ec9dafb11942a8616c0ab76cc |
| Snorkel/weak_labels.csv | 0f7ea6f8a2a340944bd8c702da2ff97ed802795b6d1d3dd18d16acd4c868153e | 20414df5e2f3a68640ac8efc03524f10e2f8a82b4226387f09810e4599adf9fe |

</details>
