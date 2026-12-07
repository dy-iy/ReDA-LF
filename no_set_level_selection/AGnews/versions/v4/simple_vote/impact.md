# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 5790 | 922 |
| LF 覆盖 | 44275 → 45463 | 5544 → 5804 |
| LF 新增 / 丢失覆盖 | 1188 / 0 | 260 / 0 |
| 聚合输出 | 42947 → 44198 | 5411 → 5661 |
| 新增 / 丢失输出 | 1397 / 146 | 284 / 34 |
| 预测变化样本 | 1544 | 318 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1897 → 2077 | 191 → 230 |
| 概率变化样本 | 1774 | 354 |
| 最大概率差的均值 | 0.010664 | 0.018335 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.14% | 42.94% |
| 全量 Macro-F1 | 56.49% | 58.24% |

验证集：修复 236 · 退化 20 · 新增误标 48


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_tech_device_format | 1592 | 220 |
| lf_world_asia_trade_disaster | 83 | 66 |
| lf_business_holiday_retail | 131 | 84 |
| lf_world_diplomacy_org | 2489 | 358 |
| lf_business_deal_finance | 1529 | 199 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0a4561bcae919d0f8e1921c1715e6bf226fa874ca61ed46b0a8ded00efc0e5f7 | 8279ae9e780aee7ecb2b50dcdaa5950b834a6f49f83b169c24391f17784a5551 |
| results/lf_votes.csv | 2708cb0d6dc12453f409bdc993bdba768b005052376ccda5acdbdf5d1bb51c81 | f616dda273b4c4f3b3841d4edc1df2f0369ac7a4d2465ecaf4fa7cc61ec6efaa |
| simple_vote/weak_labels.csv | 4c22b7e289d33ae29dfe28993ad7325070edd9ad34479458825f54c4c020ab98 | 38bed3e3fe9db3a5544fba160d48f86ff56fdd8c36badd8ce0554f1c1faa5561 |

</details>
