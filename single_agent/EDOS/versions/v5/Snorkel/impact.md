# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 494 | 81 |
| LF 覆盖 | 1805 → 1879 | 276 → 274 |
| LF 新增 / 丢失覆盖 | 209 / 135 | 28 / 30 |
| 聚合输出 | 1805 → 1879 | 276 → 274 |
| 新增 / 丢失输出 | 209 / 135 | 28 / 30 |
| 预测变化样本 | 361 | 61 |
| 类别翻转 | 17 | 3 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 2 → 5 | 1 → 2 |
| 概率变化样本 | 2014 | 304 |
| 最大概率差的均值 | 0.008343 | 0.009493 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 6.90% | 6.60% |
| 全量 Macro-F1 | 8.62% | 7.84% |

验证集：修复 18 · 退化 24 · 新增误标 13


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
| Snorkel/metrics.json | cc09e2ac798a99466f2050d7a8480ad4152275c817b40d8a40111884e0fd3635 | 116ff86df9b7b214fbbe81d317b25414ed29a1f7cd89042ead7cced9ac2b72dd |
| results/lf_votes.csv | bf2cf24fa957095f86f4827f306addf8eb0dcd4e1e6c04567e811936413326a9 | c56232167f4af1e23518d726f87485637599e55bd3bf1e3be4f89fd530d7d78f |
| Snorkel/weak_labels.csv | 3679b9a32c6739d3e38b9b71ca31aeb74d970b3790674891a03dc0c84b82fb89 | 549028b0cf5afc1e12b56c899e44864b3d24ce028d39ac79a65ac981920bf514 |

</details>
