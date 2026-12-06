# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 100 |
| 投票变化样本 | 241 | 25 |
| LF 覆盖 | 548 → 647 | 54 → 66 |
| LF 新增 / 丢失覆盖 | 99 / 0 | 12 / 0 |
| 聚合输出 | 548 → 647 | 54 → 66 |
| 新增 / 丢失输出 | 99 / 0 | 12 / 0 |
| 预测变化样本 | 101 | 12 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 6 → 14 | 0 → 1 |
| 概率变化样本 | 508 | 50 |
| 最大概率差的均值 | 0.031273 | 0.042180 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 54.00% | 66.00% |
| 全量 Macro-F1 | 68.11% | 79.52% |

验证集：修复 12 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_casual_banter_disagreement | 74 | 11 |
| lf_loss_hindsight_admission | 32 | 4 |
| lf_macro_cycle_analysis_no_pitch | 43 | 6 |
| lf_self_custody_security_advice | 23 | 2 |
| lf_conversion_skeptic_testimony | 98 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 64bf3679f16b0459c120cacb7af267d56abfb0cd96a52073bf71dc6322439082 | 062bf6c29c0e4504a99cec7496c35d9aaeaea80fb289eea81a8501dc9cf9e20a |
| results/lf_votes.csv | a8a72c0ee279a93c49ffc63b30f47c4129f3bbbad1e7f66dc2b192cff1ae91d9 | de46e614757efda6653018ba419f8c6c2ed2734a9ba524758b1a4296794b2f1a |
| Snorkel/weak_labels.csv | ba5d1ba529ca852d4754f42455d6159b5fc44774c1982b6241dbfae410fe9e71 | 49fde1e9915d810f633722af069eb25a95eb5254b2df35c88785892ebb309d5d |

</details>
