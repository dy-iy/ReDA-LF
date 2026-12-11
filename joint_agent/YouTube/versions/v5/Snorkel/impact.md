# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 398 | 48 |
| LF 覆盖 | 1057 → 1075 | 98 → 107 |
| LF 新增 / 丢失覆盖 | 40 / 22 | 9 / 0 |
| 聚合输出 | 1057 → 1075 | 98 → 107 |
| 新增 / 丢失输出 | 40 / 22 | 9 / 0 |
| 预测变化样本 | 83 | 11 |
| 类别翻转 | 21 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 25 → 43 | 1 → 4 |
| 概率变化样本 | 930 | 94 |
| 最大概率差的均值 | 0.050771 | 0.072154 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.33% | 84.17% |
| 全量 Macro-F1 | 85.93% | 88.42% |

验证集：修复 9 · 退化 2 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 145 | 18 |
| lf_short_affect_reaction | 240 | 38 |
| lf_channel_cta_bundle | 102 | 9 |
| lf_price_listing_promo | 2 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 1803c4a2286123ca67da680429ce1dba6e25857271b58db458cc8b76b9835082 | 71cecc7e6963a237f1d282e3a3eb25b96980aeeccd928d738022d3c55580163d |
| results/lf_votes.csv | 9c814d42212717bb72436935fc4fb63899aacda307042d7c43ec581a120087bc | 1b6bb9b79bf8f92ebd0e0f7792689b68c9819c4dc0104b5626b56d4c22827c58 |
| Snorkel/weak_labels.csv | d172edb661f90cb1fe5037f615ade8e5e75d39185d32fc64c22b27aadff5f446 | 9e969ce880a30a99f693566c6d612fc5f18f5a8b24a594539cea39a340a2fb59 |

</details>
