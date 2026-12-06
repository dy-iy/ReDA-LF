# v7 → v8 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1400 | 150 |
| LF 覆盖 | 3747 → 3874 | 421 → 440 |
| LF 新增 / 丢失覆盖 | 127 / 0 | 19 / 0 |
| 聚合输出 | 3742 → 3857 | 420 → 438 |
| 新增 / 丢失输出 | 128 / 13 | 19 / 1 |
| 预测变化样本 | 141 | 20 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 26 → 44 | 3 → 3 |
| 概率变化样本 | 152 | 21 |
| 最大概率差的均值 | 0.015810 | 0.019400 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 83.60% | 87.20% |
| 全量 Macro-F1 | 93.37% | 94.25% |

验证集：修复 19 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_wat_typo_question_ham | 905 | 97 |
| lf_dont_casual_clause_ham | 247 | 16 |
| lf_greeting_wellwish_ham | 110 | 10 |
| lf_personal_fact_phone_ham | 389 | 46 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | a93ec87ffbbe343ce1a23f0e402cdcf4a849a1e382aca26dedd27806aeab7e4c | ece36eea3ed305b84623ce8e7fb9f6780c1ad65fc195e8f47939283362eaf233 |
| results/lf_votes.csv | 33e89bd064fb460728770b1f2eedb1c961b4ef5c98a7e4b9be1be0b781bde2d0 | bff956a3b0c8a4933026c1a0f7ca24b8bc697dca15a751e4871b166a77805e97 |
| simple_vote/weak_labels.csv | d1509ab03c36373880d6757c577e1613ac80def5bb193e661410ef02c05901fc | b7e469009d1a7c39bdf8795b26d5aa6dcc1a2637407979caa5a06c5b08aff923 |

</details>
