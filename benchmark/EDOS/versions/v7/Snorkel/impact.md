# v5 → v7 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 4097 | 584 |
| LF 覆盖 | 3656 → 5795 | 521 → 836 |
| LF 新增 / 丢失覆盖 | 2631 / 492 | 381 / 66 |
| 聚合输出 | 3656 → 5795 | 521 → 836 |
| 新增 / 丢失输出 | 2631 / 492 | 381 / 66 |
| 预测变化样本 | 5157 | 737 |
| 类别翻转 | 2034 | 290 |
| 投票未变但聚合预测变化 | 1800 | 264 |
| LF 冲突 | 170 → 83 | 14 → 13 |
| 概率变化样本 | 6287 | 902 |
| 最大概率差的均值 | 0.129179 | 0.130100 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 21.80% | 26.10% |
| 全量 Macro-F1 | 22.57% | 32.98% |

验证集：修复 381 · 退化 295 · 新增误标 290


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
| Snorkel/metrics.json | 08ec66f236c75b4863aac5e8cb203882a82cf7160494649a2a39c0054aa018f3 | 0e6e35d44184da29d04e29103d79b5a452890d938fcd0d46fcdf788afb07acdb |
| results/lf_votes.csv | 9d22f5e1240573d1da95a58e36ab1dde28ea1cd553a8c19c1baffaa61ed8f2ff | 4785e381ae0e018e54da2f3787153e68feb306a8e2af263f85f718b1319d8ea3 |
| Snorkel/weak_labels.csv | 5da7a0e4df0c408d61c218efe7ce0475ad65b6db071d420c75ae75a3316194cb | c45a1b613e57a219a49decb56552a8c03a2b6941fdd5b12126e4ea1cfdd89f53 |

</details>
