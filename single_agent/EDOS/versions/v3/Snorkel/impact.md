# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 188 | 42 |
| LF 覆盖 | 720 → 843 | 108 → 135 |
| LF 新增 / 丢失覆盖 | 123 / 0 | 27 / 0 |
| 聚合输出 | 720 → 843 | 108 → 135 |
| 新增 / 丢失输出 | 123 / 0 | 27 / 0 |
| 预测变化样本 | 126 | 29 |
| 类别翻转 | 3 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 0 | 0 → 0 |
| 概率变化样本 | 843 | 135 |
| 最大概率差的均值 | 0.001669 | 0.002483 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 1.40% | 2.30% |
| 全量 Macro-F1 | 1.73% | 3.08% |

验证集：修复 18 · 退化 0 · 新增误标 11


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
| Snorkel/metrics.json | 6e8dd938ef179eac7189bc4f5d87cf4c490cf68de280a87fa69a139192f8595d | 5b149e15b99ba2293cabeda0ebd01fdde6a4958c75eec43a9ece8198e449bd95 |
| results/lf_votes.csv | 83b5f775d12ab4bcf63b39ae89335d0ee6510ba08a1ced90e160a45016c15e2f | 585382a9f247cd7bbfec2f837b972ada81b13be76202e7a435b4b77f785512af |
| Snorkel/weak_labels.csv | 4a3d288525aa1247aa5462258619b90e9c217b56d7002ada993cc233382b1efb | 3e4e64c889b52f2922f099dcc35b44d1e5c514b9630477c5b9e24447d8316f79 |

</details>
