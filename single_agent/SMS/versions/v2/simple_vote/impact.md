# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1393 | 173 |
| LF 覆盖 | 266 → 1440 | 30 → 176 |
| LF 新增 / 丢失覆盖 | 1188 / 14 | 147 / 1 |
| 聚合输出 | 266 → 1437 | 30 → 174 |
| 新增 / 丢失输出 | 1186 / 15 | 145 / 1 |
| 预测变化样本 | 1201 | 146 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 3 | 0 → 2 |
| 概率变化样本 | 1201 | 146 |
| 最大概率差的均值 | 0.131372 | 0.146000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.80% | 33.80% |
| 全量 Macro-F1 | 24.15% | 65.38% |

验证集：修复 140 · 退化 0 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_free_offer | 58 | 11 |
| lf_stop | 453 | 58 |
| lf_short_reply | 665 | 80 |
| lf_family | 123 | 13 |
| lf_meeting | 187 | 27 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 391fb2b0b31a4ee25cce7348b575181225d6f798a7a8db9a473b78ca85902022 | beb6d363bd9b5b83028a743989318aaadfd395c74406645609f368b2dfedc8c7 |
| results/lf_votes.csv | 4419c3ace81edd693fd8a1a9be4e312190e756a7cfdc116d3d2c14eaf433655e | 4cea983c1dd2c40b74c44b7c6d4f3e86d23aeb7427719cf3ee490d0e7b1bcfc1 |
| simple_vote/weak_labels.csv | 7602264fb0a99930305d752fb5d0e547590bd4aed18f22fc3a519a425b605a7b | 277da5a0c0c0d7aeea8ff94312ef4ed13d19f10f3118b3eb76ee0cb7fb5d24b8 |

</details>
