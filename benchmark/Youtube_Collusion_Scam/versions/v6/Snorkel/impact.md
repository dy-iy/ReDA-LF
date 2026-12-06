# v5 → v6 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 253 | 65 |
| LF 覆盖 | 829 → 835 | 265 → 264 |
| LF 新增 / 丢失覆盖 | 45 / 39 | 5 / 6 |
| 聚合输出 | 829 → 835 | 265 → 264 |
| 新增 / 丢失输出 | 45 / 39 | 5 / 6 |
| 预测变化样本 | 84 | 11 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 60 → 7 | 16 → 2 |
| 概率变化样本 | 496 | 155 |
| 最大概率差的均值 | 0.032235 | 0.027815 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 83.77% | 84.42% |
| 全量 Macro-F1 | 90.48% | 91.26% |

验证集：修复 5 · 退化 3 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_vs_solicitation_net | 143 | 42 |
| lf_multispeaker_qa_no_solicit | 84 | 21 |
| lf_patience_hold_no_pitch | 62 | 11 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 33033fca417640eb3b76bda0be2f01a70e8354c0270b72035736469c654cf1e8 | b587d4e40396741e11d9e5c2b4b7a267df43389f36f45d01824c9c6bc9dffebe |
| results/lf_votes.csv | c041326158e2d0f1e0eb98f4eb9d2de7ee919201c87bc08fe84b6bbd441952f2 | cd2829d675f65c9fff6a0e45c8f97c95f23b1173306f11104517948042cad9bb |
| Snorkel/weak_labels.csv | 628347d69baf5c1724c3c4e6beae568da03a531a7ae36892a749476e418fb6ac | 2b354080b853e20ec6d3daefc9745a06e4e35eaa92106d89df9f374bf3b74a12 |

</details>
