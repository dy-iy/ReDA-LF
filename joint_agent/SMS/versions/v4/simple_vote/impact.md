# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 556 | 57 |
| LF 覆盖 | 2042 → 2161 | 214 → 230 |
| LF 新增 / 丢失覆盖 | 173 / 54 | 19 / 3 |
| 聚合输出 | 1998 → 2129 | 210 → 229 |
| 新增 / 丢失输出 | 189 / 58 | 22 / 3 |
| 预测变化样本 | 258 | 28 |
| 类别翻转 | 11 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 82 → 50 | 8 → 5 |
| 概率变化样本 | 281 | 31 |
| 最大概率差的均值 | 0.030755 | 0.031167 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.60% | 45.60% |
| 全量 Macro-F1 | 67.65% | 73.20% |

验证集：修复 25 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_personal_chat | 102 | 9 |
| lf_account_statement_scam | 11 | 3 |
| lf_ringtone_download_offer | 28 | 5 |
| lf_casual_plan_confirm | 316 | 34 |
| lf_placeholder_ham | 115 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3deaa1d830f1eaaa66f867c89e71f2e5d15d59cc603c741e27149efdb01777d9 | 60a27e410e69fa399d0c603eaf6656be31607f2ca6f0c0b266797c66a5772ad6 |
| results/lf_votes.csv | 3f05cc42bb884dd17a228ad0a1adeaf0e059271e16e66f0d90682684281c2689 | ddf6c450d3eac7b1973d185bb85e0c2a4d511bafb7e49ddc2fedbd4e390ef76d |
| simple_vote/weak_labels.csv | 5edfd9b056456cd338090a7eee85a1d63d5b907e930fd7a180435993d2c463dc | c7a1756abe39b29f59ad34db628c1c7df81570deaaac348149aaa7ffd304a9b1 |

</details>
