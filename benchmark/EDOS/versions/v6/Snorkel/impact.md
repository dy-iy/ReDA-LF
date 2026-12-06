# v5 → v6 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 796 | 103 |
| LF 覆盖 | 3656 → 3222 | 521 → 470 |
| LF 新增 / 丢失覆盖 | 94 / 528 | 17 / 68 |
| 聚合输出 | 3656 → 3222 | 521 → 470 |
| 新增 / 丢失输出 | 94 / 528 | 17 / 68 |
| 预测变化样本 | 630 | 85 |
| 类别翻转 | 8 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 170 → 41 | 14 → 5 |
| 概率变化样本 | 3748 | 538 |
| 最大概率差的均值 | 0.005541 | 0.005628 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.80% | 19.70% |
| 全量 Macro-F1 | 22.57% | 20.99% |

验证集：修复 5 · 退化 47 · 新增误标 12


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
| Snorkel/metrics.json | 08ec66f236c75b4863aac5e8cb203882a82cf7160494649a2a39c0054aa018f3 | 49fa046db898aaee081cf92a8fbc780f48945c9d83645931373b28a48938550b |
| results/lf_votes.csv | 9d22f5e1240573d1da95a58e36ab1dde28ea1cd553a8c19c1baffaa61ed8f2ff | f647958931988c6ae7e08df2be965653701c8272fd0f3449d78207bd44d09637 |
| Snorkel/weak_labels.csv | 5da7a0e4df0c408d61c218efe7ce0475ad65b6db071d420c75ae75a3316194cb | 8f2f561d2577c8919585fddad4e488f70fe0f41b7d47ec5fc8d686ed67e1dfbc |

</details>
