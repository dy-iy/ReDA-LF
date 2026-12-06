# v5 → v6 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 253 | 65 |
| LF 覆盖 | 829 → 835 | 265 → 264 |
| LF 新增 / 丢失覆盖 | 45 / 39 | 5 / 6 |
| 聚合输出 | 812 → 832 | 259 → 263 |
| 新增 / 丢失输出 | 60 / 40 | 10 / 6 |
| 预测变化样本 | 100 | 16 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 60 → 7 | 16 → 2 |
| 概率变化样本 | 140 | 26 |
| 最大概率差的均值 | 0.047818 | 0.033604 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 82.14% | 84.09% |
| 全量 Macro-F1 | 89.63% | 91.10% |

验证集：修复 9 · 退化 3 · 新增误标 1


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
| simple_vote/metrics.json | 5a43f66c6dd609c17680a73e0b61338d050466e24564c6848262e523f3c9c29e | 630c41dc198bae662672920820ba552152f1d6cea18e5eab2c969e022d1178d7 |
| results/lf_votes.csv | c041326158e2d0f1e0eb98f4eb9d2de7ee919201c87bc08fe84b6bbd441952f2 | cd2829d675f65c9fff6a0e45c8f97c95f23b1173306f11104517948042cad9bb |
| simple_vote/weak_labels.csv | 71a31827990d7edd8fa43648e46817d2861d34978d165f578679f134bc4b4286 | d35e7789730f4edbb5d2e346f638507c67a2d4d889804efb45b488bbbfbae675 |

</details>
