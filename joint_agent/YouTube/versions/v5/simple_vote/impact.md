# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 398 | 48 |
| LF 覆盖 | 1057 → 1075 | 98 → 107 |
| LF 新增 / 丢失覆盖 | 40 / 22 | 9 / 0 |
| 聚合输出 | 1038 → 1057 | 98 → 105 |
| 新增 / 丢失输出 | 59 / 40 | 9 / 2 |
| 预测变化样本 | 103 | 12 |
| 类别翻转 | 4 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 25 → 43 | 1 → 4 |
| 概率变化样本 | 108 | 13 |
| 最大概率差的均值 | 0.027768 | 0.050278 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 79.17% | 85.83% |
| 全量 Macro-F1 | 86.90% | 91.05% |

验证集：修复 10 · 退化 2 · 新增误标 0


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
| simple_vote/metrics.json | e01f920feb999575177de8fe3edcad5341c44a8696d04f355f3d25d26981ab74 | ca0038f4dd2dfccecf7a8edadc5dace0a386f94fa25e20a4683173cc906b4874 |
| results/lf_votes.csv | 9c814d42212717bb72436935fc4fb63899aacda307042d7c43ec581a120087bc | 1b6bb9b79bf8f92ebd0e0f7792689b68c9819c4dc0104b5626b56d4c22827c58 |
| simple_vote/weak_labels.csv | 6a1906df94d16816f5a91feecfb40cc3df0f4ed28eeec4358ee5ba9091f7340a | 4492f374269a03bb322ce8add28b8e8ca690015520edbab51caa8ca19f197f9f |

</details>
