# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 100 |
| 投票变化样本 | 470 | 45 |
| LF 覆盖 | 309 → 548 | 34 → 54 |
| LF 新增 / 丢失覆盖 | 245 / 6 | 20 / 0 |
| 聚合输出 | 309 → 548 | 34 → 54 |
| 新增 / 丢失输出 | 245 / 6 | 20 / 0 |
| 预测变化样本 | 255 | 21 |
| 类别翻转 | 4 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 6 | 0 → 0 |
| 概率变化样本 | 421 | 40 |
| 最大概率差的均值 | 0.097162 | 0.105759 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.00% | 54.00% |
| 全量 Macro-F1 | 48.08% | 68.11% |

验证集：修复 21 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_independent_risk_discussion | 10 | 2 |
| lf_profit_testimony_polarity | 319 | 31 |
| lf_impersonation_scam_warning | 85 | 8 |
| lf_price_target_speculation_thread | 31 | 5 |
| lf_wealth_transformation_testimonial | 79 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 79d2ec5534f13d1c26c2c0377e6261fe8ba9fc5c2dc74ff464c7a7c48d045423 | 64bf3679f16b0459c120cacb7af267d56abfb0cd96a52073bf71dc6322439082 |
| results/lf_votes.csv | a10b07bce66863c10299e6e7aaeeed1fbd5cccef550a2817e35026986e5579dc | a8a72c0ee279a93c49ffc63b30f47c4129f3bbbad1e7f66dc2b192cff1ae91d9 |
| Snorkel/weak_labels.csv | f25df2afe9f848a4036cab8a960ca69edae7ed553de690258b492b0c2bdd2db6 | ba5d1ba529ca852d4754f42455d6159b5fc44774c1982b6241dbfae410fe9e71 |

</details>
