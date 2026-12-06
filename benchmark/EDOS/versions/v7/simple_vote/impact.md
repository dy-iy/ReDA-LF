# v5 → v7 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 4097 | 584 |
| LF 覆盖 | 3656 → 5795 | 521 → 836 |
| LF 新增 / 丢失覆盖 | 2631 / 492 | 381 / 66 |
| 聚合输出 | 3490 → 5715 | 507 → 823 |
| 新增 / 丢失输出 | 2772 / 547 | 392 / 76 |
| 预测变化样本 | 3319 | 468 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 170 → 83 | 14 → 13 |
| 概率变化样本 | 3322 | 468 |
| 最大概率差的均值 | 0.118560 | 0.117000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.70% | 37.95% |
| 全量 Macro-F1 | 31.49% | 46.93% |

验证集：修复 350 · 退化 25 · 新增误标 42


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_casual_advice | 2 | 4 |
| lf_sexist_violent_target_female | 677 | 82 |
| lf_sexist_third_person_female_slur | 481 | 65 |
| lf_not_sexist_no_female_reference | 2878 | 427 |
| lf_sexist_women_negative_generalization | 84 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 09cc39fdb19fd522d0ea1b8f748c61df3842ee132b2245cbd8920d83483fa34a | 15778c267962ef89bb64bcdb81f404130169cd6cf894e73246bff095a1d69dbb |
| results/lf_votes.csv | 9d22f5e1240573d1da95a58e36ab1dde28ea1cd553a8c19c1baffaa61ed8f2ff | 4785e381ae0e018e54da2f3787153e68feb306a8e2af263f85f718b1319d8ea3 |
| simple_vote/weak_labels.csv | 285c2dfd8e0aaf6a72764bb68e021c4779c3c9a42c2d71368c60286f67bc1304 | a6bc9006946f75f927ae0d56f0de75214cefdafc047316fe543c5b2771797c5a |

</details>
