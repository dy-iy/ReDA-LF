# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 100 |
| 投票变化样本 | 45 | 5 |
| LF 覆盖 | 647 → 667 | 66 → 68 |
| LF 新增 / 丢失覆盖 | 20 / 0 | 2 / 0 |
| 聚合输出 | 647 → 667 | 66 → 68 |
| 新增 / 丢失输出 | 20 / 0 | 2 / 0 |
| 预测变化样本 | 23 | 2 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 14 → 14 | 1 → 1 |
| 概率变化样本 | 416 | 41 |
| 最大概率差的均值 | 0.007936 | 0.007432 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.00% | 68.00% |
| 全量 Macro-F1 | 79.52% | 81.11% |

验证集：修复 2 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_crypto_holding_philosophy | 45 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 062bf6c29c0e4504a99cec7496c35d9aaeaea80fb289eea81a8501dc9cf9e20a | e8bbb726da47452a73fe7fa9ca8cfd355ebb46ab7b84ce0c8adb710b4911040e |
| results/lf_votes.csv | de46e614757efda6653018ba419f8c6c2ed2734a9ba524758b1a4296794b2f1a | 5b843f8fc1ed39b34adf8686e59e71ab317324c4d46d7d8b952ae8cf1af7436f |
| Snorkel/weak_labels.csv | 49fde1e9915d810f633722af069eb25a95eb5254b2df35c88785892ebb309d5d | 9752753fb43059da9302e7f50e4e2a203c9ca2c3ecf41eb1e174a663d9fdc765 |

</details>
