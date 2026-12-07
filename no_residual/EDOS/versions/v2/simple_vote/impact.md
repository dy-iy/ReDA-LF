# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1000 | 147 |
| LF 覆盖 | 288 → 1245 | 46 → 190 |
| LF 新增 / 丢失覆盖 | 957 / 0 | 144 / 0 |
| 聚合输出 | 286 → 1235 | 46 → 190 |
| 新增 / 丢失输出 | 954 / 5 | 144 / 0 |
| 预测变化样本 | 959 | 144 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 10 | 0 → 0 |
| 概率变化样本 | 959 | 144 |
| 最大概率差的均值 | 0.034250 | 0.036000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 2.25% | 8.25% |
| 全量 Macro-F1 | 6.68% | 14.96% |

验证集：修复 120 · 退化 0 · 新增误标 24


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_general_profanity | 823 | 117 |
| lf_sexist_sexual_objectification | 124 | 24 |
| lf_sexist_women_generalization | 35 | 4 |
| lf_not_sexist_meta_rebuttal | 21 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4477468300470c42980c3a0d0523b3b4a2177f0f1bed80526177b275254d9bc0 | 044f9eea547da8897d048d9bccbf95f7c9a3caf7ff048546cd506eea13c83764 |
| results/lf_votes.csv | f124034edee5f242c93cf3338d80f1de71b179a050f31cdc974cb2f897fda13f | 9d7ca71377ad32b00e226776be179f7430cf5e701ecf564cf5b3de6988a5f203 |
| simple_vote/weak_labels.csv | 0f88a3c0d29cba0b374f334fd054b896f1ebdb1345a0b808a3d5cf04463da48a | 2add286f6fac18246475512238495d04966718f2c08b0b4cfa999610c3399de3 |

</details>
