# v2 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1205 | 201 |
| LF 覆盖 | 720 → 1805 | 108 → 276 |
| LF 新增 / 丢失覆盖 | 1133 / 48 | 182 / 14 |
| 聚合输出 | 720 → 1803 | 108 → 275 |
| 新增 / 丢失输出 | 1133 / 50 | 182 / 15 |
| 预测变化样本 | 1183 | 197 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 2 | 0 → 1 |
| 概率变化样本 | 1183 | 197 |
| 最大概率差的均值 | 0.042250 | 0.049250 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 4.80% | 11.60% |
| 全量 Macro-F1 | 14.89% | 26.05% |

验证集：修复 140 · 退化 4 · 新增误标 42


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_generalization | 49 | 6 |
| lf_sexist_gender_slurs | 290 | 42 |
| lf_sexist_targeted_insult | 119 | 32 |
| lf_not_sexist_neutral_conversation | 751 | 122 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 29a0a9bf33782c6eb00e3981d051814da73677c18b08a58e092fe0e45ddb88eb | 252bfd9c7b6a3766b40ed42df57c290f62d993da18068ca0e1c132efa69ae039 |
| results/lf_votes.csv | 83b5f775d12ab4bcf63b39ae89335d0ee6510ba08a1ced90e160a45016c15e2f | bf2cf24fa957095f86f4827f306addf8eb0dcd4e1e6c04567e811936413326a9 |
| simple_vote/weak_labels.csv | 27dc244ae622dcfbfb766af7f0302d58355e706fa031deb2f8767c81c7f53642 | aa06e2067837a692ece995d9bca6a4709bd1a7337e9ee10de6d2c3f538ea24b0 |

</details>
