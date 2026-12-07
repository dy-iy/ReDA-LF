# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 278 | 87 |
| LF 覆盖 | 1009 → 1018 | 274 → 277 |
| LF 新增 / 丢失覆盖 | 9 / 0 | 3 / 0 |
| 聚合输出 | 1001 → 1009 | 274 → 277 |
| 新增 / 丢失输出 | 9 / 1 | 3 / 0 |
| 预测变化样本 | 11 | 4 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 24 → 26 | 3 → 1 |
| 概率变化样本 | 20 | 6 |
| 最大概率差的均值 | 0.005392 | 0.009307 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 86.69% | 87.99% |
| 全量 Macro-F1 | 91.49% | 92.51% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lex_skeptic_majority_thread | 2 | 3 |
| lf_multiple_seekers_same_mentor | 235 | 77 |
| lf_mrs_named_mentor_thread | 119 | 36 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 7a4937ef7d1cb374cb6f5adf4ba549aa727e95e428fc5db3d657c55478c67bb7 | da6795be1fd9852f571eda75d6c8df93095a94b39c0bfdcce6156f22e18fbe75 |
| results/lf_votes.csv | c856ac2b7c18defc3e718bec432d2d0e9c749f49aead7ec41e2d9a1cba75e0ca | 0effadfad87828473b1b1294bf4f9b1dfe43da3f7cf987cce35360ec09db2b12 |
| simple_vote/weak_labels.csv | b5eee569a3ac55663916a69c1afb007fc13028a6f109bcdff22f7a9c6ae79bdf | ebedc10140f27aaaad0dc271f790601b425f966d43468703944ef9923062f6e7 |

</details>
