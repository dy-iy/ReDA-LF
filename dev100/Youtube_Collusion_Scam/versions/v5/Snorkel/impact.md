# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 100 |
| 投票变化样本 | 120 | 19 |
| LF 覆盖 | 667 → 699 | 68 → 75 |
| LF 新增 / 丢失覆盖 | 32 / 0 | 7 / 0 |
| 聚合输出 | 667 → 699 | 68 → 75 |
| 新增 / 丢失输出 | 32 / 0 | 7 / 0 |
| 预测变化样本 | 34 | 7 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 14 → 16 | 1 → 1 |
| 概率变化样本 | 459 | 48 |
| 最大概率差的均值 | 0.015607 | 0.033880 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 68.00% | 75.00% |
| 全量 Macro-F1 | 81.11% | 86.08% |

验证集：修复 7 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_altcoin_technical_debate_no_pitch | 57 | 14 |
| lf_market_cycle_timing_discussion_0 | 54 | 8 |
| lf_trading_manager_growth_testimonial | 16 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | e8bbb726da47452a73fe7fa9ca8cfd355ebb46ab7b84ce0c8adb710b4911040e | 91dff61cac7c425774ec7b1fc37f26b896e6fc3a4f266094d81235cb91502b1e |
| results/lf_votes.csv | 5b843f8fc1ed39b34adf8686e59e71ab317324c4d46d7d8b952ae8cf1af7436f | 2ca8c9f6569c8628853d63e9828e43d8cc5c79ce6b368a639538e91d0ff13915 |
| Snorkel/weak_labels.csv | 9752753fb43059da9302e7f50e4e2a203c9ca2c3ecf41eb1e174a663d9fdc765 | d0bb6e3477c0c8966f683605c6ed290bff1f89fbc535892bfb1341b3353e5f10 |

</details>
