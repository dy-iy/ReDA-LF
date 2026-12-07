# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 4840 | 619 |
| LF 覆盖 | 45463 → 46760 | 5804 → 5971 |
| LF 新增 / 丢失覆盖 | 1413 / 116 | 192 / 25 |
| 聚合输出 | 45463 → 46760 | 5804 → 5971 |
| 新增 / 丢失输出 | 1413 / 116 | 192 / 25 |
| 预测变化样本 | 1778 | 274 |
| 类别翻转 | 249 | 57 |
| 投票未变但聚合预测变化 | 87 | 38 |
| LF 冲突 | 2077 → 2155 | 230 → 227 |
| 概率变化样本 | 46876 | 5996 |
| 最大概率差的均值 | 0.026081 | 0.027350 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 43.38% | 44.74% |
| 全量 Macro-F1 | 58.38% | 59.70% |

验证集：修复 203 · 退化 40 · 新增误标 44


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_diplomacy_org | 175 | 58 |
| lf_world_nuclear_proliferation | 741 | 120 |
| lf_business_energy_commodity | 2707 | 219 |
| lf_tech_gaming_entertainment | 735 | 147 |
| lf_business_ma_consideration | 501 | 77 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 58aa41080f5957fcd78ab17eca2054be394504b9cab2d9d652f89656777d38c5 | d147ee6cad066e89881548435865f190df188fc2c34e4798fda358d8bcd986af |
| results/lf_votes.csv | f616dda273b4c4f3b3841d4edc1df2f0369ac7a4d2465ecaf4fa7cc61ec6efaa | 9aa0bba79bd3092087f8815d58830ee424281bfe8644635f0f0a664a950af7b9 |
| Snorkel/weak_labels.csv | 922c93ff6d3050159ca110b4d1545a52f43680255e0b2001945d30a2fc7d3fc0 | 05ad188da00068191196648b58184315ed00712429f602399ae180ad218ca1a7 |

</details>
