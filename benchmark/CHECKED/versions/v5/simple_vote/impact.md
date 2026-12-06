# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1485 | 212 |
| 投票变化样本 | 16 | 3 |
| LF 覆盖 | 614 → 622 | 148 → 151 |
| LF 新增 / 丢失覆盖 | 8 / 0 | 3 / 0 |
| 聚合输出 | 610 → 616 | 147 → 150 |
| 新增 / 丢失输出 | 8 / 2 | 3 / 0 |
| 预测变化样本 | 10 | 3 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 7 | 1 → 1 |
| 概率变化样本 | 11 | 3 |
| 最大概率差的均值 | 0.003591 | 0.007075 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 69.34% | 70.75% |
| 全量 Macro-F1 | 78.35% | 79.99% |

验证集：修复 3 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_fake_mass_transfer_rumor | 3 | 1 |
| lf_real_qna_conference | 13 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 93efc2fb0918bfd75e41aeb0bc8b63b01bfad472c507232c3abb82d38ba92d59 | a68d003575c5ffc3490ebc163e88da3159725e633992397b1c1cf6cea4105378 |
| results/lf_votes.csv | 2633328f52807b51612e43f518bafce586b6f0c8a242a564f52614995e5457eb | c62b7ec933061c733474d63c4daa5f9a838c1bedd59cf6fd2497e1c8b095d11b |
| simple_vote/weak_labels.csv | 2c73a05655d7ba8a7f85fb44c85d2f5a67ed316b9d719b699d702ae22de535b0 | 159c8e094f321fea6b2737690e9bcf62874a44118acdb57b0f78ee861bf4f7d1 |

</details>
