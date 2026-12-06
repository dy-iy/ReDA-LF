# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1485 | 212 |
| 投票变化样本 | 15 | 10 |
| LF 覆盖 | 331 → 342 | 85 → 91 |
| LF 新增 / 丢失覆盖 | 11 / 0 | 6 / 0 |
| 聚合输出 | 331 → 342 | 85 → 91 |
| 新增 / 丢失输出 | 11 / 0 | 6 / 0 |
| 预测变化样本 | 11 | 6 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 0 | 0 → 0 |
| 概率变化样本 | 11 | 6 |
| 最大概率差的均值 | 0.003704 | 0.014151 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.68% | 41.51% |
| 全量 Macro-F1 | 52.62% | 61.51% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_fake_heroic_expert_rumor | 15 | 10 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | d7dcbba78aed7b445acd6211045e3e7e041653bcdb901be4761d1988e3529673 | 6f8cc602636924dd8b5fc3e8d6fead852e1b7c677867c43d357f9037f6520e32 |
| results/lf_votes.csv | 7b1d988bba91644939cf35212bee0cfd19ec95c349fd610f3b3ff3842ef72c8d | eb71a68a31eaa668fb070c00bca97cc6afdd18e22a8890c6f005aee52be2ab35 |
| simple_vote/weak_labels.csv | df4c5da685a39d697f0d0fc3f05e05ccd34cb3bbe47d0e0910d4221aa7b9e8c6 | 9dddad95bbaac45fb43aaaf6a58cd8fdb9dd5d713f727625b4bbf432a2c9377c |

</details>
