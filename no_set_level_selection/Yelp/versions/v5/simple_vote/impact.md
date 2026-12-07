# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 4555 | 609 |
| LF 覆盖 | 16446 → 17438 | 2145 → 2284 |
| LF 新增 / 丢失覆盖 | 1027 / 35 | 145 / 6 |
| 聚合输出 | 16224 → 17096 | 2119 → 2240 |
| 新增 / 丢失输出 | 1073 / 201 | 147 / 26 |
| 预测变化样本 | 1286 | 176 |
| 类别翻转 | 12 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 366 → 670 | 41 → 79 |
| 概率变化样本 | 1460 | 196 |
| 最大概率差的均值 | 0.021914 | 0.024276 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 51.42% | 54.50% |
| 全量 Macro-F1 | 64.11% | 67.15% |

验证集：修复 130 · 退化 13 · 新增误标 20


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
| simple_vote/metrics.json | 5c15648066db38c2353116376aea0ac264564e3c74cd0786cf24d63e3cbfcc9e | 96b17e24eb92c7e97223a6a999c8b665f4e1d2bfd283eda771c064f4eb2112f3 |
| results/lf_votes.csv | d7dcaf963f35b2effdc1846c8b12776edb1194b117baf845b697d9a41719c3c9 | ae5a9607576cbad3c0cf7390b787829bf0558c3806cf5307bdada8f106d828ff |
| simple_vote/weak_labels.csv | 83585f177444cbda347519fe04f8549d0baec4c958e4865a3f90f19893482f38 | 84d58aa314d58b624e67af9a11a74ebce2ef30a8ffd2b330d2efd46667096d98 |

</details>
