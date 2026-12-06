# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 9363 | 1224 |
| LF 覆盖 | 14945 → 17066 | 1908 → 2188 |
| LF 新增 / 丢失覆盖 | 2292 / 171 | 299 / 19 |
| 聚合输出 | 14945 → 17066 | 1908 → 2188 |
| 新增 / 丢失输出 | 2292 / 171 | 299 / 19 |
| 预测变化样本 | 2812 | 367 |
| 类别翻转 | 349 | 49 |
| 投票未变但聚合预测变化 | 12 | 1 |
| LF 冲突 | 748 → 1704 | 96 → 208 |
| 概率变化样本 | 11892 | 1439 |
| 最大概率差的均值 | 0.036622 | 0.037729 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.97% | 50.89% |
| 全量 Macro-F1 | 57.33% | 64.27% |

验证集：修复 291 · 退化 28 · 新增误标 57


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
| Snorkel/metrics.json | aae0b4e62d08676b7c1045ae693cb14227686c465e88ec0904795bba7000d766 | 7a765a80d3b0fe6ceccdf0211dae8456bd1cdbc31702d9a80b90d9a2baf9ce39 |
| results/lf_votes.csv | e512517bd2a0a150186b041322f3558ec2c15c84e6eed8f920f77ae3380aed6e | f160df67c79236cf73935dae394d5512505901675f341d254b49eeaa8aba847c |
| Snorkel/weak_labels.csv | 45fef9ad01123e946fab3319ee108cd6328525ef391d6f0258a40c8999e8cc22 | a28d1a1072f134c368da929bbeb647f5e92cf5e487eb692463c9fe8de4762aa2 |

</details>
