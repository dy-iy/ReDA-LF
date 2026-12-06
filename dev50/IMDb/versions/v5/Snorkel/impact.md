# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 50 |
| 投票变化样本 | 5504 | 17 |
| LF 覆盖 | 12426 → 13709 | 41 → 46 |
| LF 新增 / 丢失覆盖 | 2080 / 797 | 5 / 0 |
| 聚合输出 | 12426 → 13709 | 41 → 46 |
| 新增 / 丢失输出 | 2080 / 797 | 5 / 0 |
| 预测变化样本 | 3202 | 7 |
| 类别翻转 | 325 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 760 → 590 | 3 → 3 |
| 概率变化样本 | 12421 | 40 |
| 最大概率差的均值 | 0.065166 | 0.078579 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.00% | 86.00% |
| 全量 Macro-F1 | 83.53% | 89.34% |

验证集：修复 5 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 73 | 1 |
| lf_struct_final_sentence_verdict | 5000 | 15 |
| lf_pat_neg_waste_time_money | 838 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5efcf87eda45ae5db4cc383a2448d12b73921bb4aa17eb2d6c0a136d71200bfb | ffea26ddfd0df4e7fb6961cf6bdc4393baa22de7f350ec335b41f1e1bed6da71 |
| results/lf_votes.csv | 765e83f1c50f326a0285efd22a4022fe03110096c5d53465e54cb2e0dd4c1e85 | 36df43678850f558690a1aff7d19a1ff6191aca697f8f6f33654a99a5ea27fc5 |
| Snorkel/weak_labels.csv | 935d8a2d9c6041f571412f1832ffcae3b92aeb7ec954f73e083fd994e77a602c | 3fe5c5d680605736b374ceaf959e0d75b61a6a81e731f30a1c967b47fe117da6 |

</details>
