# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1846 | 188 |
| LF 覆盖 | 266 → 1983 | 30 → 203 |
| LF 新增 / 丢失覆盖 | 1717 / 0 | 173 / 0 |
| 聚合输出 | 266 → 1927 | 30 → 200 |
| 新增 / 丢失输出 | 1701 / 40 | 173 / 3 |
| 预测变化样本 | 1741 | 176 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 56 | 0 → 3 |
| 概率变化样本 | 1741 | 176 |
| 最大概率差的均值 | 0.190440 | 0.176000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.80% | 38.20% |
| 全量 Macro-F1 | 24.15% | 60.22% |

验证集：修复 164 · 退化 2 · 新增误标 9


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
| simple_vote/metrics.json | 391fb2b0b31a4ee25cce7348b575181225d6f798a7a8db9a473b78ca85902022 | 1437d4e1d55561c7b7cd4e315665dad23b11d83d330256afabba29f065e4a5d1 |
| results/lf_votes.csv | 4419c3ace81edd693fd8a1a9be4e312190e756a7cfdc116d3d2c14eaf433655e | 98174a390aca2b8af2835859754b51351beece384047a6988358a083a36cd42e |
| simple_vote/weak_labels.csv | 7602264fb0a99930305d752fb5d0e547590bd4aed18f22fc3a519a425b605a7b | d1c19bba211fe522ad1e3f3a0bf69296fb6a09e366a9a563e4be9834f8957405 |

</details>
