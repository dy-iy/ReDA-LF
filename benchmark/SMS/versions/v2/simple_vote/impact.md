# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1538 | 184 |
| LF 覆盖 | 266 → 1609 | 30 → 193 |
| LF 新增 / 丢失覆盖 | 1343 / 0 | 163 / 0 |
| 聚合输出 | 266 → 1603 | 30 → 192 |
| 新增 / 丢失输出 | 1339 / 2 | 162 / 0 |
| 预测变化样本 | 1341 | 162 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 15 | 0 → 1 |
| 概率变化样本 | 1345 | 162 |
| 最大概率差的均值 | 0.146613 | 0.162000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.80% | 38.20% |
| 全量 Macro-F1 | 24.15% | 69.29% |

验证集：修复 162 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_premium_shortcode_spam | 452 | 49 |
| lf_logistics_question_ham | 553 | 75 |
| lf_chatty_balance_ham | 701 | 73 |
| lf_link_invite_spam | 68 | 9 |
| lf_ack_short_ham | 22 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 391fb2b0b31a4ee25cce7348b575181225d6f798a7a8db9a473b78ca85902022 | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed |
| results/lf_votes.csv | 4419c3ace81edd693fd8a1a9be4e312190e756a7cfdc116d3d2c14eaf433655e | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 |
| simple_vote/weak_labels.csv | 7602264fb0a99930305d752fb5d0e547590bd4aed18f22fc3a519a425b605a7b | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 |

</details>
