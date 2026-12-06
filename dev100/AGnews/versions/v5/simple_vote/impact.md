# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 100 |
| 投票变化样本 | 9594 | 15 |
| LF 覆盖 | 55781 → 53693 | 73 → 71 |
| LF 新增 / 丢失覆盖 | 536 / 2624 | 1 / 3 |
| 聚合输出 | 54059 → 52330 | 70 → 69 |
| 新增 / 丢失输出 | 1101 / 2830 | 2 / 3 |
| 预测变化样本 | 3943 | 5 |
| 类别翻转 | 12 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2412 → 1732 | 4 → 2 |
| 概率变化样本 | 4184 | 6 |
| 最大概率差的均值 | 0.029020 | 0.038333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 66.00% | 67.00% |
| 全量 Macro-F1 | 76.91% | 78.77% |

验证集：修复 2 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 8090 | 11 |
| lf_business_finance_lexicon | 670 | 2 |
| lf_biz_jobs_corporate | 890 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | aef6b31f753b989676da75c511f2ee23e777789e51ca0de7cbddffe9bd2fba05 | 5fc3dc5bc349881a25310d7fa13813b7f19fcfdbfe56be0142ca2e188ab1c028 |
| results/lf_votes.csv | 175c2e799f5abff5c9834e3108ec60dbb8be4ade75dcb406dd32ddd4c34fa0a8 | 7a09d450076e420ade46dfcaaed2ffd3c83105fd4604459c6b27927233ab5572 |
| simple_vote/weak_labels.csv | f1d9a98d965b3a9765c01c0a2a07d4500dc629418756cf396fbe87bca028dfa1 | 404a172826170207f1c3afb8cad60f2754332c44e52d6bd7416dd250c38cd6c7 |

</details>
