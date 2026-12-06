# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 6267 | 849 |
| LF 覆盖 | 25859 → 24580 | 3271 → 3102 |
| LF 新增 / 丢失覆盖 | 29 / 1308 | 5 / 174 |
| 聚合输出 | 25859 → 24580 | 3271 → 3102 |
| 新增 / 丢失输出 | 29 / 1308 | 5 / 174 |
| 预测变化样本 | 2256 | 305 |
| 类别翻转 | 919 | 126 |
| 投票未变但聚合预测变化 | 394 | 47 |
| LF 冲突 | 4598 → 3656 | 605 → 504 |
| 概率变化样本 | 17507 | 2262 |
| 最大概率差的均值 | 0.051598 | 0.055591 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 74.47% | 70.39% |
| 全量 Macro-F1 | 80.00% | 77.49% |

验证集：修复 47 · 退化 202 · 新增误标 84


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_service | 694 | 94 |
| lf_positive_return | 590 | 96 |
| lf_positive_general | 622 | 92 |
| lf_positive_food_experience | 4680 | 618 |
| lf_positive_atmosphere_and_convenience | 1094 | 133 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 04ecabdcb33312f7c3ff1dfb4a71889423933867fe3ead2b3a681b1c78e98e98 | ce153863dd9c7aaaa667cc490e0779ef899c2b08d47550d5319739f98dc57072 |
| results/lf_votes.csv | 522de28e3a3bf14615aad726bb7d7deecc7a81d71a055d165643f8fd043e2815 | 22cd096606d02dd5335d84f8e2c9fed6ebd62a986d8ce7e60941088ff484b023 |
| Snorkel/weak_labels.csv | e5c6cc0758eb322f79ff5c874eb4a786205083603804fbe0508405ebe1bf79f8 | a4019146d53a26b6da085c3786f7bc87ccc5fd0f57fa8bd7e19adde646f80dd5 |

</details>
