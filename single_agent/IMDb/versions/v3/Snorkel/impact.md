# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 3006 | 408 |
| LF 覆盖 | 4452 → 6150 | 572 → 828 |
| LF 新增 / 丢失覆盖 | 1698 / 0 | 256 / 0 |
| 聚合输出 | 4452 → 6150 | 572 → 828 |
| 新增 / 丢失输出 | 1698 / 0 | 256 / 0 |
| 预测变化样本 | 1760 | 265 |
| 类别翻转 | 62 | 9 |
| 投票未变但聚合预测变化 | 14 | 2 |
| LF 冲突 | 117 → 361 | 18 → 44 |
| 概率变化样本 | 5802 | 794 |
| 最大概率差的均值 | 0.045267 | 0.048867 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.56% | 27.16% |
| 全量 Macro-F1 | 31.81% | 40.64% |

验证集：修复 194 · 退化 4 · 新增误标 71


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_good_film_phrase | 1165 | 179 |
| lf_negative_bad_film_phrase | 413 | 55 |
| lf_negative_worst_ever | 414 | 45 |
| lf_negative_disappointment_letdown | 440 | 63 |
| lf_positive_recommend_it_worth | 797 | 90 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 552b4f115c12dd06ce98f13380d6694e2f108b1a0b2a82808d7bfbbe3c33cc40 | a35fe19c3e4413cbf26fb10c71e489d7efa954d659e4a1b04506f9a7c9ba9848 |
| results/lf_votes.csv | a9f4ae47655dd1a81c3545d24415ad183526ff4708511a0a30629b87296b806a | b49cf31d3ea2e57e4b0d63619ed079ee20c46effd04fd90c5cf4cc66aca3c0c7 |
| Snorkel/weak_labels.csv | 1043e0274ea6b3157ca985216f8b183a088cd49d1faf36f2ce810b01bf90cfbb | 525ddb9eda8acfd602369772763efc6f58bc8df90185ac1438d600096320b425 |

</details>
