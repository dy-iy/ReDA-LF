# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 17726 | 1924 |
| LF 覆盖 | 51189 → 54045 | 6031 → 6404 |
| LF 新增 / 丢失覆盖 | 3384 / 528 | 435 / 62 |
| 聚合输出 | 51189 → 54045 | 6031 → 6404 |
| 新增 / 丢失输出 | 3384 / 528 | 435 / 62 |
| 预测变化样本 | 5359 | 682 |
| 类别翻转 | 1447 | 185 |
| 投票未变但聚合预测变化 | 656 | 110 |
| LF 冲突 | 2549 → 2693 | 311 → 304 |
| 概率变化样本 | 53582 | 6399 |
| 最大概率差的均值 | 0.067408 | 0.068004 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.08% | 46.48% |
| 全量 Macro-F1 | 57.20% | 60.49% |

验证集：修复 484 · 退化 77 · 新增误标 122


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_finance_energy | 2098 | 256 |
| lf_sports_game_report | 3808 | 499 |
| lf_science_research_signal | 2341 | 235 |
| lf_business_market_terms | 6677 | 556 |
| lf_tech_internet_security | 3757 | 453 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | c09320a6d8a693d61f1d0f865f7295fec2481452524ac59abd4683c93a62e25d | 8faaaebb5b452638fbd01acc6973cea5d0bf5886b00e6af17bc9a0657aa327de |
| results/lf_votes.csv | 0b2ac53f3120699b76a6c6c8bc8320ea346dab0274219241f021809bf88f49cd | 59364d64d4b073700c5e7973654b423e24c1767a282afa949894018161c63f61 |
| Snorkel/weak_labels.csv | fc515351d954461bac71cb8341d72fe2cceda59d2496de1f439f52ad25e27d9d | fdc6b6cd0ad6e8ce74ae7eee4240878101ebecdf539ea71bec3358272b431605 |

</details>
