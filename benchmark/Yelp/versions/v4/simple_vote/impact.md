# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 9363 | 1224 |
| LF 覆盖 | 14945 → 17066 | 1908 → 2188 |
| LF 新增 / 丢失覆盖 | 2292 / 171 | 299 / 19 |
| 聚合输出 | 14541 → 16396 | 1861 → 2111 |
| 新增 / 丢失输出 | 2467 / 612 | 322 / 72 |
| 预测变化样本 | 3262 | 419 |
| 类别翻转 | 183 | 25 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 748 → 1704 | 96 → 208 |
| 概率变化样本 | 4002 | 519 |
| 最大概率差的均值 | 0.059993 | 0.061719 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.97% | 50.79% |
| 全量 Macro-F1 | 57.96% | 65.11% |

验证集：修复 300 · 退化 41 · 新增误标 47


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 1095 | 148 |
| lf_neg_negated_praise | 4018 | 491 |
| lf_neg_price_value_complaint | 1698 | 199 |
| lf_pos_return_intent | 1130 | 194 |
| lf_pos_tail_praise_lexicon | 4131 | 548 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9a5db68a2e0efafb4f3b7cdb8fb17666308994c1bf15d0e2774c27a6e9cff9d9 | ced87ce941333e024919475205bba5048e07af77c0036b9d0656ddba888ef754 |
| results/lf_votes.csv | e512517bd2a0a150186b041322f3558ec2c15c84e6eed8f920f77ae3380aed6e | f160df67c79236cf73935dae394d5512505901675f341d254b49eeaa8aba847c |
| simple_vote/weak_labels.csv | de6ce325bc9d3b7dd7242d85ac9b4d045008fb7347cb6412815e08f01d355b82 | 26854bbc2800503837c68ff3af82ba5ba426ff7edcbdd4e75d438191f3f75779 |

</details>
