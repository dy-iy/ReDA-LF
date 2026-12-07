# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1369 | 121 |
| LF 覆盖 | 3278 → 3456 | 350 → 373 |
| LF 新增 / 丢失覆盖 | 178 / 0 | 23 / 0 |
| 聚合输出 | 3278 → 3456 | 350 → 373 |
| 新增 / 丢失输出 | 178 / 0 | 23 / 0 |
| 预测变化样本 | 184 | 23 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 6 | 0 |
| LF 冲突 | 11 → 12 | 1 → 1 |
| 概率变化样本 | 1474 | 154 |
| 最大概率差的均值 | 0.019595 | 0.020100 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 69.40% | 74.00% |
| 全量 Macro-F1 | 84.62% | 88.00% |

验证集：修复 23 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_net_promo_personal | 522 | 50 |
| lf_ham_discourse_particles | 193 | 11 |
| lf_ham_personal_question | 449 | 34 |
| lf_ham_first_person_narrative | 435 | 40 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7525209040f97c47d400c32d32bfd36e04759e81e100425f056b677b83928504 | f719c354fad817e31abbdca3e836c29cc71d3ff3a68452bec01664beddfaa0e0 |
| results/lf_votes.csv | 2449e3d9ea5a7b61f167d609fc1979a99c63b4d14a23955bec138ad70afdf827 | 30d8333f2346c7163b98d1af4379fb8d8accaee3dac0bb79c1bb0aa2e9ccb4d9 |
| Snorkel/weak_labels.csv | 3421745853b0b950c263636d3eed012337e21af18a6dac9fbb2eb077f40c63d6 | b4729ff402e51851dbcf3ba73308f79a109b7a47b86680f5e69f30f29414434f |

</details>
