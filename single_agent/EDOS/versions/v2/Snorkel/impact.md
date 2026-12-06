# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 463 | 66 |
| LF 覆盖 | 288 → 720 | 46 → 108 |
| LF 新增 / 丢失覆盖 | 433 / 1 | 62 / 0 |
| 聚合输出 | 288 → 720 | 46 → 108 |
| 新增 / 丢失输出 | 433 / 1 | 62 / 0 |
| 预测变化样本 | 434 | 62 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2 → 0 | 0 → 0 |
| 概率变化样本 | 721 | 108 |
| 最大概率差的均值 | 0.003588 | 0.003622 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 0.80% | 1.40% |
| 全量 Macro-F1 | 1.03% | 1.73% |

验证集：修复 12 · 退化 0 · 新增误标 50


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
| Snorkel/metrics.json | 0deb9e218e373260ed09df953b67e4b7d594c298cf8e1355a256ebdc81b0142c | 6e8dd938ef179eac7189bc4f5d87cf4c490cf68de280a87fa69a139192f8595d |
| results/lf_votes.csv | f124034edee5f242c93cf3338d80f1de71b179a050f31cdc974cb2f897fda13f | 83b5f775d12ab4bcf63b39ae89335d0ee6510ba08a1ced90e160a45016c15e2f |
| Snorkel/weak_labels.csv | 25d6c1a224c1ed63699982d24d619be75fd453d55d4ab44368ab636985e4cfbc | 4a3d288525aa1247aa5462258619b90e9c217b56d7002ada993cc233382b1efb |

</details>
