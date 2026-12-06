# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1485 | 212 |
| 投票变化样本 | 15 | 10 |
| LF 覆盖 | 331 → 342 | 85 → 91 |
| LF 新增 / 丢失覆盖 | 11 / 0 | 6 / 0 |
| 聚合输出 | 331 → 342 | 85 → 91 |
| 新增 / 丢失输出 | 11 / 0 | 6 / 0 |
| 预测变化样本 | 15 | 8 |
| 类别翻转 | 4 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 0 | 0 → 0 |
| 概率变化样本 | 133 | 27 |
| 最大概率差的均值 | 0.002961 | 0.012292 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.32% | 37.26% |
| 全量 Macro-F1 | 36.96% | 41.60% |

验证集：修复 2 · 退化 0 · 新增误标 6


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_fake_heroic_expert_rumor | 15 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | ca70c1f4b0c28dd2330d876ff298ec471d807ce1d9ca9f977f24653edfdecb1c | 111dbc6cd123475c303c5f10666dde8e6085e1fc257c59dcd853da2ebdd4bcdc |
| results/lf_votes.csv | 7b1d988bba91644939cf35212bee0cfd19ec95c349fd610f3b3ff3842ef72c8d | eb71a68a31eaa668fb070c00bca97cc6afdd18e22a8890c6f005aee52be2ab35 |
| Snorkel/weak_labels.csv | 7834d462f2ffb6213735678783d9a2451e450226014a1d435202ae98d86db7c6 | cdbcce351cf79eb5c7578aef906e5aa4ada28e573e0e40199dc7f00b36ed68b4 |

</details>
