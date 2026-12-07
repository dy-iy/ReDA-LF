# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 112 | 16 |
| LF 覆盖 | 815 → 808 | 68 → 73 |
| LF 新增 / 丢失覆盖 | 19 / 26 | 7 / 2 |
| 聚合输出 | 813 → 803 | 66 → 73 |
| 新增 / 丢失输出 | 19 / 29 | 9 / 2 |
| 预测变化样本 | 50 | 12 |
| 类别翻转 | 2 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5 → 9 | 3 → 0 |
| 概率变化样本 | 53 | 12 |
| 最大概率差的均值 | 0.015174 | 0.051389 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 53.33% | 60.83% |
| 全量 Macro-F1 | 68.01% | 75.41% |

验证集：修复 10 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 10 | 3 |
| lf_ham_affection_balance | 39 | 6 |
| lf_long_solicitation_pitch | 66 | 6 |
| lf_age_nostalgia_years | 11 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6aaf9046d023710180bdbbcc51b32ca5380cf79f67c01ec3b2bda2258acd644e | 9a97aaae0cee9c4fa35be9201bfcab2ea2c6577511918f50cce37ba808b981c4 |
| results/lf_votes.csv | 1ca77c989a8192faf38baf83f3a41f8e44dc4f249f951ac81e5f4a8ed8846b01 | ee10d2e4782fd5ac2b2d20341063a7eb2caab771bdf4173bf5d23932fe7493d0 |
| simple_vote/weak_labels.csv | 3490cb0f8eb0b7bae32c226cf8472407a6ae3c5f1ea4c1ac54b76c1e694d009c | f635fa1721ba1303d42ad3773279235b6ec45154d9fe1a6e998978cfbd791c92 |

</details>
