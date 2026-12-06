# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 100 |
| 投票变化样本 | 6679 | 25 |
| LF 覆盖 | 20162 → 21230 | 70 → 77 |
| LF 新增 / 丢失覆盖 | 1154 / 86 | 9 / 2 |
| 聚合输出 | 20162 → 21230 | 70 → 77 |
| 新增 / 丢失输出 | 1154 / 86 | 9 / 2 |
| 预测变化样本 | 2727 | 12 |
| 类别翻转 | 1487 | 1 |
| 投票未变但聚合预测变化 | 216 | 0 |
| LF 冲突 | 2312 → 2395 | 4 → 4 |
| 概率变化样本 | 16606 | 55 |
| 最大概率差的均值 | 0.086116 | 0.086012 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.00% | 69.00% |
| 全量 Macro-F1 | 68.59% | 77.77% |

验证集：修复 10 · 退化 1 · 新增误标 0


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
| Snorkel/metrics.json | a3b79e640ca68f5a6675b7e75e8bf0104359d7c8efd4065403a499f56a5619c7 | 7e3b05199d8ccb8b777c1f29a4ad98e88f28463fd8997a53e2eac3729cfebdcd |
| results/lf_votes.csv | 8c2d1a44e33bca2e816c2383402fc32202424faea02b4b5b52e285b83af7ba1c | 4152c18a9dfaa24b998610ce06229ffa4143ab648eb23176e31148a6a05a52a6 |
| Snorkel/weak_labels.csv | a34f30a147b1c01a0893e441c205565f283a0f18620c3f35046c636d5c6014e2 | b72ec09be797df3db72aa4021cf535d87726905619caabae091d2c44987a68ec |

</details>
