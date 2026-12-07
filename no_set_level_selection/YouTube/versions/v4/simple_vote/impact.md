# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 33 | 1 |
| LF 覆盖 | 808 → 841 | 73 → 74 |
| LF 新增 / 丢失覆盖 | 33 / 0 | 1 / 0 |
| 聚合输出 | 803 → 836 | 73 → 74 |
| 新增 / 丢失输出 | 33 / 0 | 1 / 0 |
| 预测变化样本 | 33 | 1 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 9 | 0 → 0 |
| 概率变化样本 | 33 | 1 |
| 最大概率差的均值 | 0.009786 | 0.004167 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.83% | 61.67% |
| 全量 Macro-F1 | 75.41% | 76.13% |

验证集：修复 1 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_playlist_boilerplate | 33 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9a97aaae0cee9c4fa35be9201bfcab2ea2c6577511918f50cce37ba808b981c4 | 88f22d26e622f7fdb6665c1801b0a86bb4416211b9938389f2f4be5807eeff68 |
| results/lf_votes.csv | ee10d2e4782fd5ac2b2d20341063a7eb2caab771bdf4173bf5d23932fe7493d0 | 182ca8b73f480dc1398f226c671a5fae716a8af812326d0f5a4dadba269d90a3 |
| simple_vote/weak_labels.csv | f635fa1721ba1303d42ad3773279235b6ec45154d9fe1a6e998978cfbd791c92 | c4c23ad4900eb0aec6beba8bc4af5288e2fecb4ceb6459fc9d0c70ec81e54665 |

</details>
