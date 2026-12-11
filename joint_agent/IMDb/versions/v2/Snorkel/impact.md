# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6499 | 816 |
| LF 覆盖 | 2815 → 8071 | 337 → 1010 |
| LF 新增 / 丢失覆盖 | 5256 / 0 | 673 / 0 |
| 聚合输出 | 2815 → 8071 | 337 → 1010 |
| 新增 / 丢失输出 | 5256 / 0 | 673 / 0 |
| 预测变化样本 | 5297 | 677 |
| 类别翻转 | 41 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 242 | 13 → 41 |
| 概率变化样本 | 8071 | 1010 |
| 最大概率差的均值 | 0.141806 | 0.144380 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.08% | 34.32% |
| 全量 Macro-F1 | 21.29% | 48.12% |

验证集：修复 556 · 退化 0 · 新增误标 121


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 4523 | 576 |
| lf_neg_lexicon_balance | 942 | 132 |
| lf_neg_verdict_imperative | 694 | 86 |
| lf_neg_critique_cluster | 288 | 33 |
| lf_pos_praise_cluster | 842 | 114 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | bfd2da8951ebdea3b46487c66cd90b1c7a05139f8c8a10b7439ae82d79567212 | 3ea46b0b2600f3551abdc9a16ae2da90e99c5a330a99cf9e41f4b4ab2380deb5 |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | f9cadb3521b378703a50fedc13868b2ee9fac1fd6db28e336bb75aa7b7625d19 |
| Snorkel/weak_labels.csv | 0f2c144ddc167503e13cb1a07d68ed5f96c42434f1a46391cead2a601d9d93b9 | f3c598ecb35f8422640382cd36bf80d366e4226345301cb34d4f07554910f553 |

</details>
