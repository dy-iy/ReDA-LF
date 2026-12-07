# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 4840 | 619 |
| LF 覆盖 | 45463 → 46760 | 5804 → 5971 |
| LF 新增 / 丢失覆盖 | 1413 / 116 | 192 / 25 |
| 聚合输出 | 44198 → 45508 | 5661 → 5838 |
| 新增 / 丢失输出 | 1544 / 234 | 207 / 30 |
| 预测变化样本 | 1779 | 237 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2077 → 2155 | 230 → 227 |
| 概率变化样本 | 1902 | 251 |
| 最大概率差的均值 | 0.012924 | 0.014305 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 42.94% | 44.52% |
| 全量 Macro-F1 | 58.24% | 59.85% |

验证集：修复 197 · 退化 7 · 新增误标 10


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
| simple_vote/metrics.json | 8279ae9e780aee7ecb2b50dcdaa5950b834a6f49f83b169c24391f17784a5551 | 2b8f677438cfb000e573cf5be3e603aa1d260fd0a811c1f253c07b046acb1ec0 |
| results/lf_votes.csv | f616dda273b4c4f3b3841d4edc1df2f0369ac7a4d2465ecaf4fa7cc61ec6efaa | 9aa0bba79bd3092087f8815d58830ee424281bfe8644635f0f0a664a950af7b9 |
| simple_vote/weak_labels.csv | 38bed3e3fe9db3a5544fba160d48f86ff56fdd8c36badd8ce0554f1c1faa5561 | d87617096ec2f40642adb57c27a0b8cc2495ce517e558774dba7bda68eb1f6bf |

</details>
