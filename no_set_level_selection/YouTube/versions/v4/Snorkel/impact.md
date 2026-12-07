# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 33 | 1 |
| LF 覆盖 | 808 → 841 | 73 → 74 |
| LF 新增 / 丢失覆盖 | 33 / 0 | 1 / 0 |
| 聚合输出 | 808 → 841 | 73 → 74 |
| 新增 / 丢失输出 | 33 / 0 | 1 / 0 |
| 预测变化样本 | 33 | 1 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 9 | 0 → 0 |
| 概率变化样本 | 522 | 38 |
| 最大概率差的均值 | 0.003557 | 0.001644 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.00% | 60.83% |
| 全量 Macro-F1 | 74.42% | 75.13% |

验证集：修复 1 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_playlist_boilerplate | 33 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6a4666879f3a3a9a53957df111ab96bc61c7bb9a0047edfbf60f87327ace29c1 | b666c08226fe21b8f7d028b678f4f4ecc81212644dd938760a0eadfc15dd3280 |
| results/lf_votes.csv | ee10d2e4782fd5ac2b2d20341063a7eb2caab771bdf4173bf5d23932fe7493d0 | 182ca8b73f480dc1398f226c671a5fae716a8af812326d0f5a4dadba269d90a3 |
| Snorkel/weak_labels.csv | 574efbbe8739ec7deb8e4eac5ecfdd0fb243cc0da5e83e20aa45d6f973bddea4 | fdc04e759488bf678ebac1c664fb34f0cdec88e90a0050e695baa2f169a32ee5 |

</details>
