# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1485 | 212 |
| 投票变化样本 | 541 | 125 |
| LF 覆盖 | 342 → 614 | 91 → 148 |
| LF 新增 / 丢失覆盖 | 299 / 27 | 60 / 3 |
| 聚合输出 | 342 → 614 | 91 → 148 |
| 新增 / 丢失输出 | 299 / 27 | 60 / 3 |
| 预测变化样本 | 371 | 68 |
| 类别翻转 | 45 | 5 |
| 投票未变但聚合预测变化 | 40 | 4 |
| LF 冲突 | 0 → 4 | 0 → 1 |
| 概率变化样本 | 555 | 134 |
| 最大概率差的均值 | 0.044543 | 0.054136 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.26% | 65.09% |
| 全量 Macro-F1 | 41.60% | 61.01% |

验证集：修复 63 · 退化 4 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_fake_heroic_short | 34 | 4 |
| lf_real_news_lexicon_tail | 487 | 120 |
| lf_fake_social_video_callout | 27 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 111dbc6cd123475c303c5f10666dde8e6085e1fc257c59dcd853da2ebdd4bcdc | cfcbd4fe055b4bd01a1ef9f042a7dab6c1deaa2aa2eaed8ae5b372577aa3902b |
| results/lf_votes.csv | eb71a68a31eaa668fb070c00bca97cc6afdd18e22a8890c6f005aee52be2ab35 | 2633328f52807b51612e43f518bafce586b6f0c8a242a564f52614995e5457eb |
| Snorkel/weak_labels.csv | cdbcce351cf79eb5c7578aef906e5aa4ada28e573e0e40199dc7f00b36ed68b4 | eae0fab70b2eb541f9f0ee58c8abd5421694df4bf715405ee098bdf639ceeb1e |

</details>
