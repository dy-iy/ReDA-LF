# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 5215 | 676 |
| LF 覆盖 | 9805 → 10250 | 1256 → 1324 |
| LF 新增 / 丢失覆盖 | 534 / 89 | 75 / 7 |
| 聚合输出 | 9805 → 10250 | 1256 → 1324 |
| 新增 / 丢失输出 | 534 / 89 | 75 / 7 |
| 预测变化样本 | 684 | 92 |
| 类别翻转 | 61 | 10 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 526 → 624 | 80 → 91 |
| 概率变化样本 | 5873 | 761 |
| 最大概率差的均值 | 0.021824 | 0.024482 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.20% | 45.68% |
| 全量 Macro-F1 | 57.24% | 59.63% |

验证集：修复 72 · 退化 10 · 新增误标 13


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 1064 | 125 |
| lf_neg_contrast_verdict | 899 | 117 |
| lf_neg_disappointment_balance | 1627 | 223 |
| lf_neg_tail_net_v3 | 1015 | 147 |
| lf_pos_understated_praise | 2239 | 296 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9996ad8903c9d4db6321c3f7dcba20907dd4015cc47ae912f22d47fe6970c814 | 57154836171505d9d310cd8a3106b7ee6f71ec672ca3426ed0290f7c09bd687f |
| results/lf_votes.csv | 9e2efd70494573efb1ed28148622765e73d8b2b7f1c15727aafd4cf344247bfe | 34089fac69cd612b7169948fe3a283fa7c6fb0c775bafe7a69b25c616240a8ac |
| Snorkel/weak_labels.csv | c8e1c8254f5d70b9d7b96f147476aad63dda48593ea7de4316eb71d8525d2ed2 | 13ab61219dd233a77186640103ff4fe5dd80d0654b8bb8e20a0b4dd142e58b10 |

</details>
