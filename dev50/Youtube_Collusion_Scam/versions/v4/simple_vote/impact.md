# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 50 |
| 投票变化样本 | 114 | 6 |
| LF 覆盖 | 678 → 752 | 39 → 43 |
| LF 新增 / 丢失覆盖 | 74 / 0 | 4 / 0 |
| 聚合输出 | 640 → 714 | 39 → 43 |
| 新增 / 丢失输出 | 74 / 0 | 4 / 0 |
| 预测变化样本 | 74 | 4 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 199 → 199 | 8 → 8 |
| 概率变化样本 | 76 | 4 |
| 最大概率差的均值 | 0.029591 | 0.040000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.00% | 86.00% |
| 全量 Macro-F1 | 87.97% | 92.84% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_banter_thread_no_solicitation | 114 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 371abd1662f96410e4976a1daef5d1ce4df6c40d05bb187644cc527febc67cc0 | fa4844e2c6ffdf9d09ce5529ddfca8c2a86d85367c0ac45ec8ba37ff6c502bb4 |
| results/lf_votes.csv | aa4fb75f5d30139b0c80352e8f7286db9ffd848f0ed5ef886e2544a1c849e4d7 | 5fb48761e761b02755390bff2a39cb4cc2eda076154f6b6b04e177567c956b37 |
| simple_vote/weak_labels.csv | 70f4371820bdfff114d0ca908272dde8f8ba14092cd0aef74bf9dfc5dd42a5e3 | 12f7f7d7e523a455c520cd18e68eb6016f0514c0d23cfcb4415a27fb56f00872 |

</details>
