# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 494 | 81 |
| LF 覆盖 | 1805 → 1879 | 276 → 274 |
| LF 新增 / 丢失覆盖 | 209 / 135 | 28 / 30 |
| 聚合输出 | 1803 → 1874 | 275 → 273 |
| 新增 / 丢失输出 | 209 / 138 | 28 / 30 |
| 预测变化样本 | 348 | 62 |
| 类别翻转 | 1 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 5 | 1 → 2 |
| 概率变化样本 | 348 | 63 |
| 最大概率差的均值 | 0.012464 | 0.016667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.60% | 12.25% |
| 全量 Macro-F1 | 26.05% | 27.42% |

验证集：修复 23 · 退化 10 · 新增误标 9


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sexist_generalization | 35 | 10 |
| lf_sexist_exclusion | 3 | 1 |
| lf_not_sexist_equal_rights | 312 | 36 |
| lf_sexist_targeted_insult | 114 | 28 |
| lf_not_sexist_neutral_conversation | 37 | 13 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 252bfd9c7b6a3766b40ed42df57c290f62d993da18068ca0e1c132efa69ae039 | 3b8a16a60851f1c059226e85b1b1894f027ddad0544170c91653de438c04f107 |
| results/lf_votes.csv | bf2cf24fa957095f86f4827f306addf8eb0dcd4e1e6c04567e811936413326a9 | c56232167f4af1e23518d726f87485637599e55bd3bf1e3be4f89fd530d7d78f |
| simple_vote/weak_labels.csv | aa06e2067837a692ece995d9bca6a4709bd1a7337e9ee10de6d2c3f538ea24b0 | 3c72fa5cdb38e50d4d1727f44ee2fb80c37a7a845c96c50c5855a0aedb961acb |

</details>
