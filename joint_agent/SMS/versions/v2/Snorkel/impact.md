# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1846 | 188 |
| LF 覆盖 | 266 → 1983 | 30 → 203 |
| LF 新增 / 丢失覆盖 | 1717 / 0 | 173 / 0 |
| 聚合输出 | 266 → 1983 | 30 → 203 |
| 新增 / 丢失输出 | 1717 / 0 | 173 / 0 |
| 预测变化样本 | 1799 | 184 |
| 类别翻转 | 82 | 11 |
| 投票未变但聚合预测变化 | 39 | 5 |
| LF 冲突 | 0 → 56 | 0 → 3 |
| 概率变化样本 | 1983 | 203 |
| 最大概率差的均值 | 0.066289 | 0.063321 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.40% | 35.00% |
| 全量 Macro-F1 | 2.58% | 45.52% |

验证集：修复 163 · 退化 0 · 新增误标 21


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_premium_shortcode | 128 | 16 |
| lf_personal_question | 486 | 46 |
| lf_link_invite | 85 | 9 |
| lf_personal_chat | 1336 | 133 |
| lf_ok_ack | 44 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d43943492cd0a62aabf25388e485fc229b3e4a3c96e84f3c3d35cd7dfe3fceab | d3d803d8aeb5854c4be9917a022a94b516e27f5dad35e2714cbd9ba573a1f27d |
| results/lf_votes.csv | 4419c3ace81edd693fd8a1a9be4e312190e756a7cfdc116d3d2c14eaf433655e | 98174a390aca2b8af2835859754b51351beece384047a6988358a083a36cd42e |
| Snorkel/weak_labels.csv | b20323553287591a5f20eb6a671d224da4ff0fa8847cad5c404f94caa3d22880 | e1521234efe84ad2a09c59ec45263db637472bf15244f611655012416268bef9 |

</details>
