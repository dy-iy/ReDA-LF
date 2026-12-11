# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 2159 | 299 |
| LF 覆盖 | 1558 → 3495 | 227 → 496 |
| LF 新增 / 丢失覆盖 | 1937 / 0 | 269 / 0 |
| 聚合输出 | 1558 → 3495 | 227 → 496 |
| 新增 / 丢失输出 | 1937 / 0 | 269 / 0 |
| 预测变化样本 | 2005 | 272 |
| 类别翻转 | 68 | 3 |
| 投票未变但聚合预测变化 | 2 | 2 |
| LF 冲突 | 6 → 26 | 0 → 5 |
| 概率变化样本 | 3495 | 496 |
| 最大概率差的均值 | 0.031085 | 0.029461 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 9.40% | 20.05% |
| 全量 Macro-F1 | 11.26% | 25.38% |

验证集：修复 213 · 退化 0 · 新增误标 59


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_res_one_vocative_gendered_slur | 338 | 35 |
| lf_res_one_negative_generalization | 92 | 17 |
| lf_res_one_objectifying_trope | 43 | 4 |
| lf_res_zero_neutral_short_question | 1693 | 243 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6d7877b12811ce90671049ff2c9f9b7119197601ce4436762a30b711629f2d4c | 32b03d11adebbb41c1bda14054c4ea3b556fffeb19361d329a628dde3cd57e07 |
| results/lf_votes.csv | c8ef7422cd57a34f8e4b8cfd998481be9a9a358d5eaa1e59985b063769ab105c | 7f0cf72d5a146c0e4012f442bde060ecc863424723c7775ebb99904a453be33b |
| Snorkel/weak_labels.csv | 1993e01a6ce69c06205cb73e4edc1054d58345c8efe0c0ff8bfbe69856c2564d | 928327361e77750309f55d0cb8c50220ef3641f6796db422a8a5f26779ebe609 |

</details>
