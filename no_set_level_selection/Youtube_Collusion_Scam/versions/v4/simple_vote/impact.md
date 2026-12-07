# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 123 | 46 |
| LF 覆盖 | 668 → 711 | 212 → 227 |
| LF 新增 / 丢失覆盖 | 43 / 0 | 15 / 0 |
| 聚合输出 | 664 → 706 | 210 → 224 |
| 新增 / 丢失输出 | 43 / 1 | 15 / 1 |
| 预测变化样本 | 44 | 16 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 8 | 2 → 3 |
| 概率变化样本 | 45 | 16 |
| 最大概率差的均值 | 0.017556 | 0.025974 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.88% | 71.10% |
| 全量 Macro-F1 | 80.05% | 82.88% |

验证集：修复 14 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_investor_holding_loss_lexicon | 93 | 39 |
| lf_content_meta_discussion | 36 | 7 |
| lf_crypto_bearish_debate_lexicon | 6 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b5bb7c787e48c1f2c43fac04df6994bae9b77101003727b39867f09191045c31 | e6a188d932672c3e021f29dcf05daf394f3d36d02d091f863a1f7f8712e90e22 |
| results/lf_votes.csv | cd509400a6306999eca8ca899da4e42c050bd3361296e0477ca9cac88c1d7286 | 887bee349c27b1c65e10547449c3d70f08c4c2fd9cf65f5f8d562ba7f672328e |
| simple_vote/weak_labels.csv | 7877b91d71711df67b9b1082903ac94b24779e90e67f67ec9baa6252cd2a1916 | 56804c972eaa14ae2768bc97726a1efcd3847e28e34311454a67d61ff0eae449 |

</details>
