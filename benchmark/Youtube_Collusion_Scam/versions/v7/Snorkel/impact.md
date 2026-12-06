# v6 → v7 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 111 | 44 |
| LF 覆盖 | 835 → 846 | 264 → 270 |
| LF 新增 / 丢失覆盖 | 11 / 0 | 6 / 0 |
| 聚合输出 | 835 → 846 | 264 → 270 |
| 新增 / 丢失输出 | 11 / 0 | 6 / 0 |
| 预测变化样本 | 12 | 6 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 8 | 2 → 2 |
| 概率变化样本 | 461 | 153 |
| 最大概率差的均值 | 0.005210 | 0.008252 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 84.42% | 86.36% |
| 全量 Macro-F1 | 91.26% | 92.35% |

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
| Snorkel/metrics.json | b587d4e40396741e11d9e5c2b4b7a267df43389f36f45d01824c9c6bc9dffebe | 87d03d25308e43cb8fc335acac19791af890990edc6762de16cc9b36e3892b04 |
| results/lf_votes.csv | cd2829d675f65c9fff6a0e45c8f97c95f23b1173306f11104517948042cad9bb | b2f8dc3276fa46261cf0b0fe485f652cc8129d01f8c70851ac880bfe2f010ce2 |
| Snorkel/weak_labels.csv | 2b354080b853e20ec6d3daefc9745a06e4e35eaa92106d89df9f374bf3b74a12 | 8da297fd4f2a92893940386b9a53a50ee4aa6176e03f8852ce3d89a6ae128d7f |

</details>
