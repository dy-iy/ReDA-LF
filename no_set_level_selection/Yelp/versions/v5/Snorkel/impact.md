# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4555 | 609 |
| LF 覆盖 | 16446 → 17438 | 2145 → 2284 |
| LF 新增 / 丢失覆盖 | 1027 / 35 | 145 / 6 |
| 聚合输出 | 16446 → 17438 | 2145 → 2284 |
| 新增 / 丢失输出 | 1027 / 35 | 145 / 6 |
| 预测变化样本 | 1285 | 177 |
| 类别翻转 | 223 | 26 |
| 投票未变但聚合预测变化 | 17 | 1 |
| LF 冲突 | 366 → 670 | 41 → 79 |
| 概率变化样本 | 13804 | 1833 |
| 最大概率差的均值 | 0.032748 | 0.034586 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 51.89% | 55.21% |
| 全量 Macro-F1 | 64.56% | 67.68% |

验证集：修复 139 · 退化 13 · 新增误标 32


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_verdict_phrase | 144 | 13 |
| lf_neg_interaction_friction | 1149 | 133 |
| lf_neg_wait_cold_arc | 1009 | 129 |
| lf_neg_food_value_net | 690 | 105 |
| lf_pos_dining_praise_net | 2090 | 296 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | baac49ced38a712a7c76de95feced072d285817bcbc7dac63883d0bf0e84732e | 72944353cb7cfcfd686291d5613956e2716b989218911350bcf5aaa27b1841d8 |
| results/lf_votes.csv | d7dcaf963f35b2effdc1846c8b12776edb1194b117baf845b697d9a41719c3c9 | ae5a9607576cbad3c0cf7390b787829bf0558c3806cf5307bdada8f106d828ff |
| Snorkel/weak_labels.csv | e3368c2be710a569ab27cba7565e2cb289a9476806cb82a950d12a7125996705 | 2ac8204271f13be31c1f9ad55ded1d183eec7cb7ea65ce9b597214423cc5b537 |

</details>
