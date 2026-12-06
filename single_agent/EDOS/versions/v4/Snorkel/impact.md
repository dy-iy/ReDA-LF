# v2 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1205 | 201 |
| LF 覆盖 | 720 → 1805 | 108 → 276 |
| LF 新增 / 丢失覆盖 | 1133 / 48 | 182 / 14 |
| 聚合输出 | 720 → 1805 | 108 → 276 |
| 新增 / 丢失输出 | 1133 / 48 | 182 / 14 |
| 预测变化样本 | 1220 | 201 |
| 类别翻转 | 39 | 5 |
| 投票未变但聚合预测变化 | 30 | 3 |
| LF 冲突 | 0 → 2 | 0 → 1 |
| 概率变化样本 | 1853 | 290 |
| 最大概率差的均值 | 0.015737 | 0.018183 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 1.40% | 6.90% |
| 全量 Macro-F1 | 1.73% | 8.62% |

验证集：修复 124 · 退化 14 · 新增误标 63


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
| Snorkel/metrics.json | 6e8dd938ef179eac7189bc4f5d87cf4c490cf68de280a87fa69a139192f8595d | cc09e2ac798a99466f2050d7a8480ad4152275c817b40d8a40111884e0fd3635 |
| results/lf_votes.csv | 83b5f775d12ab4bcf63b39ae89335d0ee6510ba08a1ced90e160a45016c15e2f | bf2cf24fa957095f86f4827f306addf8eb0dcd4e1e6c04567e811936413326a9 |
| Snorkel/weak_labels.csv | 4a3d288525aa1247aa5462258619b90e9c217b56d7002ada993cc233382b1efb | 3679b9a32c6739d3e38b9b71ca31aeb74d970b3790674891a03dc0c84b82fb89 |

</details>
