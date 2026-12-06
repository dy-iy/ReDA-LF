# v3 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 942 | 71 |
| LF 覆盖 | 1286 → 1482 | 117 → 119 |
| LF 新增 / 丢失覆盖 | 196 / 0 | 2 / 0 |
| 聚合输出 | 1286 → 1482 | 117 → 119 |
| 新增 / 丢失输出 | 196 / 0 | 2 / 0 |
| 预测变化样本 | 196 | 2 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 6 | 0 → 0 |
| 概率变化样本 | 1316 | 97 |
| 最大概率差的均值 | 0.071585 | 0.018229 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 96.67% | 98.33% |
| 全量 Macro-F1 | 97.84% | 98.70% |

验证集：修复 2 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_repetitive_copy_paste_spam | 1 | 3 |
| lf_clean_discussion_ham | 734 | 59 |
| lf_channel_begging_spam | 207 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bcb213dafbea4aefd8c19a872203e7cf03a0dd28b28a860929d484df62436ad9 | 20e916c55e775854d19878a906e146da277d3569b174875203fe1e3149f1af72 |
| results/lf_votes.csv | 26300cb5c794879dfbba5d418892154332a4b141e74ae46e04421f2186faa452 | d1840f8bb156bd4419ad09b8e6943ea4a3ffec358a433d45e17ee6924b017706 |
| Snorkel/weak_labels.csv | 55abffbb70ea8e6fec48071fd475e2944a7af140ed9f641aac4d3506aa950093 | d2d9ca41650b20d539e513f2e7645e6e1efa577001bdd8ea2228be11bce0eefb |

</details>
