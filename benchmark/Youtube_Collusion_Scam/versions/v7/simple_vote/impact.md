# v6 → v7 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 111 | 44 |
| LF 覆盖 | 835 → 846 | 264 → 270 |
| LF 新增 / 丢失覆盖 | 11 / 0 | 6 / 0 |
| 聚合输出 | 832 → 843 | 263 → 269 |
| 新增 / 丢失输出 | 11 / 0 | 6 / 0 |
| 预测变化样本 | 11 | 6 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 8 | 2 → 2 |
| 概率变化样本 | 13 | 6 |
| 最大概率差的均值 | 0.004697 | 0.009740 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 84.09% | 86.04% |
| 全量 Macro-F1 | 91.10% | 92.19% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_hype_skeptic_net | 17 | 9 |
| lf_referral_pointer_chain | 82 | 28 |
| lf_usage_fee_complaint | 5 | 1 |
| lf_technical_mechanics_debate | 15 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 630c41dc198bae662672920820ba552152f1d6cea18e5eab2c969e022d1178d7 | ecba232aa84b8e6b44928496ed0088c4b50e58bb49f2e51a1fe28cb0c8d1fedb |
| results/lf_votes.csv | cd2829d675f65c9fff6a0e45c8f97c95f23b1173306f11104517948042cad9bb | b2f8dc3276fa46261cf0b0fe485f652cc8129d01f8c70851ac880bfe2f010ce2 |
| simple_vote/weak_labels.csv | d35e7789730f4edbb5d2e346f638507c67a2d4d889804efb45b488bbbfbae675 | de64740972570c94dddbd3756511babd367809ae1c4e977b156546afeec0444c |

</details>
