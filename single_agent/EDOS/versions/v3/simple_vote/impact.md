# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 188 | 42 |
| LF 覆盖 | 720 → 843 | 108 → 135 |
| LF 新增 / 丢失覆盖 | 123 / 0 | 27 / 0 |
| 聚合输出 | 720 → 843 | 108 → 135 |
| 新增 / 丢失输出 | 123 / 0 | 27 / 0 |
| 预测变化样本 | 123 | 27 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 0 | 0 → 0 |
| 概率变化样本 | 123 | 27 |
| 最大概率差的均值 | 0.004393 | 0.006750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.80% | 5.35% |
| 全量 Macro-F1 | 14.89% | 16.09% |

验证集：修复 11 · 退化 0 · 新增误标 16


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_women_nature | 62 | 11 |
| lf_sexist_dehumanizing_tropes | 41 | 7 |
| lf_sexist_direct_violence | 86 | 24 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 29a0a9bf33782c6eb00e3981d051814da73677c18b08a58e092fe0e45ddb88eb | 42202c9ddff6d219bcb1af63ae0aa60aaff41cd93d5dc9d1310bb4b4ea9a480d |
| results/lf_votes.csv | 83b5f775d12ab4bcf63b39ae89335d0ee6510ba08a1ced90e160a45016c15e2f | 585382a9f247cd7bbfec2f837b972ada81b13be76202e7a435b4b77f785512af |
| simple_vote/weak_labels.csv | 27dc244ae622dcfbfb766af7f0302d58355e706fa031deb2f8767c81c7f53642 | 749caaeab3c20b57ca724b99d0c9b924ab8c19cc9c880d2923f2eb2dd9de9945 |

</details>
