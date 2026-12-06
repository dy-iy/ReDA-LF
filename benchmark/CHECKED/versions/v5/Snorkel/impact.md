# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1485 | 212 |
| 投票变化样本 | 16 | 3 |
| LF 覆盖 | 614 → 622 | 148 → 151 |
| LF 新增 / 丢失覆盖 | 8 / 0 | 3 / 0 |
| 聚合输出 | 614 → 622 | 148 → 151 |
| 新增 / 丢失输出 | 8 / 0 | 3 / 0 |
| 预测变化样本 | 8 | 3 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 7 | 1 → 1 |
| 概率变化样本 | 94 | 19 |
| 最大概率差的均值 | 0.000219 | 0.001042 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 65.09% | 66.04% |
| 全量 Macro-F1 | 61.01% | 61.25% |

验证集：修复 2 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_fake_mass_transfer_rumor | 3 | 1 |
| lf_real_qna_conference | 13 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | cfcbd4fe055b4bd01a1ef9f042a7dab6c1deaa2aa2eaed8ae5b372577aa3902b | d2ba25c13477128b3034b9060d2eabf92d80bb6871fd7375a26504b7863de8bb |
| results/lf_votes.csv | 2633328f52807b51612e43f518bafce586b6f0c8a242a564f52614995e5457eb | c62b7ec933061c733474d63c4daa5f9a838c1bedd59cf6fd2497e1c8b095d11b |
| Snorkel/weak_labels.csv | eae0fab70b2eb541f9f0ee58c8abd5421694df4bf715405ee098bdf639ceeb1e | ccb2f79a81f82a7ab486de548729eff302794823cde56f4e1c3206939e326e41 |

</details>
