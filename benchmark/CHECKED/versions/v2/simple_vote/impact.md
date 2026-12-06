# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1485 | 212 |
| 投票变化样本 | 266 | 72 |
| LF 覆盖 | 157 → 331 | 31 → 85 |
| LF 新增 / 丢失覆盖 | 174 / 0 | 54 / 0 |
| 聚合输出 | 157 → 331 | 31 → 85 |
| 新增 / 丢失输出 | 174 / 0 | 54 / 0 |
| 预测变化样本 | 174 | 54 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 0 | 0 → 0 |
| 概率变化样本 | 174 | 54 |
| 最大概率差的均值 | 0.058586 | 0.127358 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 14.62% | 38.68% |
| 全量 Macro-F1 | 22.22% | 52.62% |

验证集：修复 51 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_real_daily_cumulative | 144 | 50 |
| lf_fake_sensational_rumor | 6 | 6 |
| lf_fake_heroic_short | 68 | 8 |
| lf_real_briefing_speaker | 64 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2d9c2f94e5dbfffa864b1fbc035ace1dedd2621d03474a6bdb2cc1353adb02fc | d7dcbba78aed7b445acd6211045e3e7e041653bcdb901be4761d1988e3529673 |
| results/lf_votes.csv | 9507253619ceff7f7bdf9b70de1a441b19c9351784b9fbd7720dcd31c424c4b5 | 7b1d988bba91644939cf35212bee0cfd19ec95c349fd610f3b3ff3842ef72c8d |
| simple_vote/weak_labels.csv | 18d573e9765f97eccd70ec4ae931cea7f7f6c3e48413bd1658c8e96102151885 | df4c5da685a39d697f0d0fc3f05e05ccd34cb3bbe47d0e0910d4221aa7b9e8c6 |

</details>
