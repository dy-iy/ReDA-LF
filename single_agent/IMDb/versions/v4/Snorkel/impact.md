# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 2053 | 272 |
| LF 覆盖 | 6150 → 7230 | 828 → 947 |
| LF 新增 / 丢失覆盖 | 1136 / 56 | 129 / 10 |
| 聚合输出 | 6150 → 7230 | 828 → 947 |
| 新增 / 丢失输出 | 1136 / 56 | 129 / 10 |
| 预测变化样本 | 1295 | 162 |
| 类别翻转 | 103 | 23 |
| 投票未变但聚合预测变化 | 24 | 7 |
| LF 冲突 | 361 → 479 | 44 → 62 |
| 概率变化样本 | 6398 | 864 |
| 最大概率差的均值 | 0.034280 | 0.036632 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 27.16% | 31.88% |
| 全量 Macro-F1 | 40.64% | 46.15% |

验证集：修复 127 · 退化 9 · 新增误标 25


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_waste | 515 | 73 |
| lf_negative_direct_verdict | 435 | 56 |
| lf_positive_direct_verdict | 420 | 59 |
| lf_positive_personal_enjoyment | 412 | 46 |
| lf_positive_good_film_phrase | 379 | 51 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a35fe19c3e4413cbf26fb10c71e489d7efa954d659e4a1b04506f9a7c9ba9848 | 1383715560803f3cba0fd97f4afd7859706dbae5db62533dc971dc50c775d287 |
| results/lf_votes.csv | b49cf31d3ea2e57e4b0d63619ed079ee20c46effd04fd90c5cf4cc66aca3c0c7 | 8dd6e389d472cc1d4c90ff80f422400d0ff11e8be8954e96a806cc77352183b9 |
| Snorkel/weak_labels.csv | 525ddb9eda8acfd602369772763efc6f58bc8df90185ac1438d600096320b425 | ec20b72e61bf1c8fd7e605c49583088f70f5802d6cc27f068a7f422a2d0a74fa |

</details>
