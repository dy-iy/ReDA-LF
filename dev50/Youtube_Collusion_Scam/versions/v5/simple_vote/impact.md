# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 50 |
| 投票变化样本 | 224 | 10 |
| LF 覆盖 | 752 → 777 | 43 → 45 |
| LF 新增 / 丢失覆盖 | 25 / 0 | 2 / 0 |
| 聚合输出 | 714 → 741 | 43 → 45 |
| 新增 / 丢失输出 | 39 / 12 | 2 / 0 |
| 预测变化样本 | 51 | 2 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 199 → 212 | 8 → 8 |
| 概率变化样本 | 116 | 6 |
| 最大概率差的均值 | 0.019958 | 0.024667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 86.00% | 90.00% |
| 全量 Macro-F1 | 92.84% | 95.10% |

验证集：修复 2 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_thirdparty_trader_help_praise | 175 | 8 |
| lf_scam_skeptic_without_endorsement | 49 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | fa4844e2c6ffdf9d09ce5529ddfca8c2a86d85367c0ac45ec8ba37ff6c502bb4 | fa5c723857d984c29d5df36b2e693b1b69c254e9077afd207a066c5910e8129b |
| results/lf_votes.csv | 5fb48761e761b02755390bff2a39cb4cc2eda076154f6b6b04e177567c956b37 | 40394d5f12ddf2c9752004daebd5dbfc6f629d7ed2a4df25487cb5e677f17288 |
| simple_vote/weak_labels.csv | 12f7f7d7e523a455c520cd18e68eb6016f0514c0d23cfcb4415a27fb56f00872 | 928a2b0db842a87985e3466ebcc7b1398f8dc085aa7fc4f4721294dde37f9fdb |

</details>
