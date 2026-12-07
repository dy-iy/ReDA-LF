# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 3187 | 342 |
| LF 覆盖 | 266 → 3278 | 30 → 350 |
| LF 新增 / 丢失覆盖 | 3012 / 0 | 320 / 0 |
| 聚合输出 | 266 → 3268 | 30 → 349 |
| 新增 / 丢失输出 | 3012 / 10 | 320 / 1 |
| 预测变化样本 | 3023 | 321 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 11 | 0 → 1 |
| 概率变化样本 | 3023 | 321 |
| 最大概率差的均值 | 0.330708 | 0.321000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 5.80% | 69.20% |
| 全量 Macro-F1 | 24.15% | 84.54% |

验证集：修复 317 · 退化 0 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_no_digit_private | 2598 | 272 |
| lf_spam_paid_subscription | 362 | 44 |
| lf_ham_daily_personal | 489 | 54 |
| lf_ham_greeting_courtesy | 420 | 39 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 391fb2b0b31a4ee25cce7348b575181225d6f798a7a8db9a473b78ca85902022 | 2d76cd16ad15b5cab3f437e0fdfbad17363d4b4ce04a71bacd91fa9d0cd54f11 |
| results/lf_votes.csv | 4419c3ace81edd693fd8a1a9be4e312190e756a7cfdc116d3d2c14eaf433655e | 2449e3d9ea5a7b61f167d609fc1979a99c63b4d14a23955bec138ad70afdf827 |
| simple_vote/weak_labels.csv | 7602264fb0a99930305d752fb5d0e547590bd4aed18f22fc3a519a425b605a7b | 559e29c0907ba730915d5b88a1a335fad02f3d3cdb02fa4772fc181935162c54 |

</details>
