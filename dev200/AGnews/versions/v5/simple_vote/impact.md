# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 200 |
| 投票变化样本 | 2163 | 9 |
| LF 覆盖 | 43857 → 44402 | 104 → 112 |
| LF 新增 / 丢失覆盖 | 545 / 0 | 8 / 0 |
| 聚合输出 | 42785 → 43308 | 103 → 111 |
| 新增 / 丢失输出 | 615 / 92 | 8 / 0 |
| 预测变化样本 | 707 | 8 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2171 → 2284 | 1 → 1 |
| 概率变化样本 | 813 | 8 |
| 最大概率差的均值 | 0.004971 | 0.030000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.50% | 53.00% |
| 全量 Macro-F1 | 64.57% | 67.82% |

验证集：修复 7 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_scitech_web_online_service | 1235 | 3 |
| lf_business_corporate_ops | 187 | 2 |
| lf_scitech_gaming_consumer | 755 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cf0dc7c1c53d7297ea2df2a5285b237d95d18941fa63228a5240f9bccc0bc47f | 5ae28a86df5657dbe5bd0c076c9630bbd54818d129563fe699f43327afd83c6c |
| results/lf_votes.csv | 3a7c603f59b6e5f614f041348c236fae0018a011624535a795c84922197b86d5 | 74009ce5345853a08a24c3f80de4f5dca4c162d0ffb7c66682062ef5fc22461e |
| simple_vote/weak_labels.csv | 1a3139641123db4d1c5d78cd73284365a54acefe8edc87ec723bfb57412f3999 | 7a20f0ae48b26643d5f1b234b76830248d0602ee3b3f0dc0473c7ee51b0fc3aa |

</details>
