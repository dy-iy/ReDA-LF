# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1538 | 184 |
| LF 覆盖 | 266 → 1609 | 30 → 193 |
| LF 新增 / 丢失覆盖 | 1343 / 0 | 163 / 0 |
| 聚合输出 | 266 → 1609 | 30 → 193 |
| 新增 / 丢失输出 | 1343 / 0 | 163 / 0 |
| 预测变化样本 | 1510 | 182 |
| 类别翻转 | 167 | 19 |
| 投票未变但聚合预测变化 | 32 | 3 |
| LF 冲突 | 0 → 15 | 0 → 1 |
| 概率变化样本 | 1609 | 193 |
| 最大概率差的均值 | 0.077479 | 0.080436 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.40% | 32.00% |
| 全量 Macro-F1 | 2.58% | 48.78% |

验证集：修复 149 · 退化 1 · 新增误标 33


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
| Snorkel/metrics.json | d43943492cd0a62aabf25388e485fc229b3e4a3c96e84f3c3d35cd7dfe3fceab | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 |
| results/lf_votes.csv | 4419c3ace81edd693fd8a1a9be4e312190e756a7cfdc116d3d2c14eaf433655e | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 |
| Snorkel/weak_labels.csv | b20323553287591a5f20eb6a671d224da4ff0fa8847cad5c404f94caa3d22880 | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 |

</details>
