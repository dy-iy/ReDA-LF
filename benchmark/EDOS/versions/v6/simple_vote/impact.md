# v5 → v6 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 796 | 103 |
| LF 覆盖 | 3656 → 3222 | 521 → 470 |
| LF 新增 / 丢失覆盖 | 94 / 528 | 17 / 68 |
| 聚合输出 | 3490 → 3182 | 507 → 465 |
| 新增 / 丢失输出 | 230 / 538 | 28 / 70 |
| 预测变化样本 | 768 | 98 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 170 → 41 | 14 → 5 |
| 概率变化样本 | 771 | 98 |
| 最大概率差的均值 | 0.027500 | 0.024500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.70% | 21.70% |
| 全量 Macro-F1 | 31.49% | 31.43% |

验证集：修复 23 · 退化 23 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_violent_target_female | 739 | 90 |
| lf_sexist_women_stereotype_templates | 27 | 10 |
| lf_sexist_demeaning_she_copula | 30 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 09cc39fdb19fd522d0ea1b8f748c61df3842ee132b2245cbd8920d83483fa34a | 4959e9d12130154d54f0ec333ee5e528a306fac500b6ee6c8d31ca8703f737c6 |
| results/lf_votes.csv | 9d22f5e1240573d1da95a58e36ab1dde28ea1cd553a8c19c1baffaa61ed8f2ff | f647958931988c6ae7e08df2be965653701c8272fd0f3449d78207bd44d09637 |
| simple_vote/weak_labels.csv | 285c2dfd8e0aaf6a72764bb68e021c4779c3c9a42c2d71368c60286f67bc1304 | d65e8cf1d23938a17b8d3bfc653e9d37238c9607946bcc38c3bd2b3024b3883b |

</details>
