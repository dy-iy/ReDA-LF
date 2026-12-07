# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 500 | 71 |
| LF 覆盖 | 2397 → 2811 | 354 → 410 |
| LF 新增 / 丢失覆盖 | 414 / 0 | 56 / 0 |
| 聚合输出 | 2397 → 2811 | 354 → 410 |
| 新增 / 丢失输出 | 414 / 0 | 56 / 0 |
| 预测变化样本 | 489 | 67 |
| 类别翻转 | 75 | 11 |
| 投票未变但聚合预测变化 | 18 | 0 |
| LF 冲突 | 25 → 33 | 4 → 5 |
| 概率变化样本 | 1854 | 273 |
| 最大概率差的均值 | 0.007061 | 0.007087 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.55% | 15.00% |
| 全量 Macro-F1 | 18.36% | 21.89% |

验证集：修复 51 · 退化 2 · 新增误标 16


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_hypothetical_reported_speech | 23 | 4 |
| lf_sexist_feminist_derogation | 19 | 4 |
| lf_sexist_sexual_use_target | 458 | 63 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 2b9e32477dd0ab73d4e5c83d536984d1cb8d1ecb7719b5f67fb68d7346afc34b | 3cdfc2dff9beca0da46de637c65da2d4027dec4344dfdabf85a4b5f2ab0204b1 |
| results/lf_votes.csv | 356b911ddbb9c2461ec0e887a864add6289ecd28de0b53b0026c483268072b8a | f72cc484ea460792dcb0566491a59d94e6d590d17f4104d146e0c28b6f5d90b4 |
| Snorkel/weak_labels.csv | a004e46fdd948ba5d6fd3805c641877e6b3701e9076b69894116c82bc71f6e51 | ea80696f174608e72e8b65afbdcc658069b888e7ce43fc60eb9675f61f578a3b |

</details>
