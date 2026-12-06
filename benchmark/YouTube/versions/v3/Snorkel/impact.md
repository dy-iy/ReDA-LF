# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 70 | 8 |
| LF 覆盖 | 864 → 885 | 73 → 79 |
| LF 新增 / 丢失覆盖 | 21 / 0 | 6 / 0 |
| 聚合输出 | 864 → 885 | 73 → 79 |
| 新增 / 丢失输出 | 21 / 0 | 6 / 0 |
| 预测变化样本 | 32 | 7 |
| 类别翻转 | 11 | 1 |
| 投票未变但聚合预测变化 | 8 | 1 |
| LF 冲突 | 1 → 24 | 1 → 2 |
| 概率变化样本 | 698 | 59 |
| 最大概率差的均值 | 0.007359 | 0.023370 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 57.50% | 62.50% |
| 全量 Macro-F1 | 71.28% | 75.10% |

验证集：修复 6 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 6 | 1 |
| lf_nostalgia_time_reflection_ham | 37 | 4 |
| lf_urgency_social_proof_promo | 7 | 2 |
| lf_comment_bait_spam | 27 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 65c83f3fd5b3e45084fab370870f1fe512712a0c5234510d333a5b1be08e9776 | ed1b18d47ad110ecced7414e000990efe70eb2201786b680844ccc9af0027909 |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | 764e6e3275fcf3b500539bb547abca962d3fa2bf1f6670ba9f70717038c58ae7 |
| Snorkel/weak_labels.csv | d94484d483382640cf22ec8ac0f6a7bd5916224e9fb2bc5d0f4ee3dc5efafdbe | 93f6449e29feb3b84cb9ca8a78c0eab830e9fa9b1dadbf1fd067c644ec5495a7 |

</details>
