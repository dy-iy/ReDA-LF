# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 199 | 26 |
| LF 覆盖 | 1179 → 1286 | 103 → 117 |
| LF 新增 / 丢失覆盖 | 110 / 3 | 14 / 0 |
| 聚合输出 | 1177 → 1283 | 103 → 117 |
| 新增 / 丢失输出 | 112 / 6 | 14 / 0 |
| 预测变化样本 | 134 | 17 |
| 类别翻转 | 16 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 6 | 0 → 0 |
| 概率变化样本 | 135 | 17 |
| 最大概率差的均值 | 0.044484 | 0.083333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 83.33% | 97.50% |
| 全量 Macro-F1 | 89.09% | 98.70% |

验证集：修复 17 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promotional_link | 58 | 8 |
| lf_video_opinion | 46 | 4 |
| lf_promo_call_to_action_spam | 91 | 12 |
| lf_short_harmless_ham | 9 | 1 |
| lf_general_public_sentiment_ham | 16 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e0862838cc97d324f3d0338dc15b02a7b8cfc33ec2b13558a5e50fe961565720 | 3f4a624531ebfcda966744838838df8bb6b1d00475a029c5a3e4054c4436e48a |
| results/lf_votes.csv | 6436c5e8e5292c1e07215ed30fd38d98155036ba6e8810fee925a4a9ecdbdb22 | 26300cb5c794879dfbba5d418892154332a4b141e74ae46e04421f2186faa452 |
| simple_vote/weak_labels.csv | a707b4c42558dd24981f2fae70650d076e35460bebece565ea95afcafcad6e5e | 0056d45a858b41f0689daa494cd6271edacfa84763e80427528c374dafefad72 |

</details>
