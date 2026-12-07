# v2 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4660 | 573 |
| LF 覆盖 | 16683 → 16446 | 2154 → 2145 |
| LF 新增 / 丢失覆盖 | 787 / 1024 | 107 / 116 |
| 聚合输出 | 16683 → 16446 | 2154 → 2145 |
| 新增 / 丢失输出 | 787 / 1024 | 107 / 116 |
| 预测变化样本 | 2054 | 254 |
| 类别翻转 | 243 | 31 |
| 投票未变但聚合预测变化 | 24 | 2 |
| LF 冲突 | 521 → 366 | 66 → 41 |
| 概率变化样本 | 11218 | 1392 |
| 最大概率差的均值 | 0.035537 | 0.035837 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 50.47% | 51.89% |
| 全量 Macro-F1 | 61.29% | 64.56% |

验证集：修复 124 · 退化 70 · 新增误标 14


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_return | 76 | 12 |
| lf_lexpos_net | 1644 | 196 |
| lf_neg_contrast_net | 1607 | 201 |
| lf_neg_faint_verdict | 1391 | 180 |
| lf_neg_service_fail_narr | 667 | 83 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 664646894cc8bb74839e003cfadd5dd8a7e7d6cf379c189479069dcfa06c633b | baac49ced38a712a7c76de95feced072d285817bcbc7dac63883d0bf0e84732e |
| results/lf_votes.csv | b264b3fc44d802641742622c0d5279719ea50873aa59ad7dfd90b99b4ab7400d | d7dcaf963f35b2effdc1846c8b12776edb1194b117baf845b697d9a41719c3c9 |
| Snorkel/weak_labels.csv | 7511c8a3ae6cea3a1e4a286ed39ab695c0adb8b4d9510e09b11f2422d30bc858 | e3368c2be710a569ab27cba7565e2cb289a9476806cb82a950d12a7125996705 |

</details>
