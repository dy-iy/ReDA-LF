# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 463 | 66 |
| LF 覆盖 | 288 → 720 | 46 → 108 |
| LF 新增 / 丢失覆盖 | 433 / 1 | 62 / 0 |
| 聚合输出 | 286 → 720 | 46 → 108 |
| 新增 / 丢失输出 | 435 / 1 | 62 / 0 |
| 预测变化样本 | 436 | 63 |
| 类别翻转 | 0 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 0 | 0 → 0 |
| 概率变化样本 | 436 | 63 |
| 最大概率差的均值 | 0.015571 | 0.016000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.25% | 4.80% |
| 全量 Macro-F1 | 6.68% | 14.89% |

验证集：修复 51 · 退化 0 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_generalization | 22 | 6 |
| lf_sexist_gender_roles | 33 | 6 |
| lf_sexist_gender_slurs | 333 | 38 |
| lf_sexist_targeted_insult | 85 | 16 |
| lf_not_sexist_neutral_conversation | 2 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4477468300470c42980c3a0d0523b3b4a2177f0f1bed80526177b275254d9bc0 | 29a0a9bf33782c6eb00e3981d051814da73677c18b08a58e092fe0e45ddb88eb |
| results/lf_votes.csv | f124034edee5f242c93cf3338d80f1de71b179a050f31cdc974cb2f897fda13f | 83b5f775d12ab4bcf63b39ae89335d0ee6510ba08a1ced90e160a45016c15e2f |
| simple_vote/weak_labels.csv | 0f88a3c0d29cba0b374f334fd054b896f1ebdb1345a0b808a3d5cf04463da48a | 27dc244ae622dcfbfb766af7f0302d58355e706fa031deb2f8767c81c7f53642 |

</details>
