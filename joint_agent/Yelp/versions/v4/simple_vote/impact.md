# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 8609 | 1105 |
| LF 覆盖 | 18462 → 19221 | 2367 → 2467 |
| LF 新增 / 丢失覆盖 | 1083 / 324 | 148 / 48 |
| 聚合输出 | 17849 → 18733 | 2288 → 2406 |
| 新增 / 丢失输出 | 1371 / 487 | 187 / 69 |
| 预测变化样本 | 1891 | 258 |
| 类别翻转 | 33 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1098 → 1008 | 142 → 131 |
| 概率变化样本 | 2135 | 298 |
| 最大概率差的均值 | 0.030783 | 0.033803 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 52.76% | 56.47% |
| 全量 Macro-F1 | 63.20% | 67.38% |

验证集：修复 163 · 退化 22 · 新增误标 26


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_tail_recommend | 1318 | 164 |
| lf_neg_final_verdict | 2691 | 337 |
| lf_neg_service_narrative | 1009 | 123 |
| lf_pos_enthusiasm | 4325 | 579 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 835f5d6c1ecaa668089328d056ca631891552b2c3d00297dbba34b59ecf2c5d8 | 08012da44c2b15c7dfd8bcb39bea17e4fa6b11b671ee1ae9e7f75c245fbe4fc7 |
| results/lf_votes.csv | 6abbf403b8bb434a393f49f62ac9bb45b40800dd4bf1efd880a3d045470a8964 | acfec885c9cd34d4839c15b8860bc7d2647389db7d465fadfb5d4521702e0c6c |
| simple_vote/weak_labels.csv | bda109702417c5b2fcb6e1d23fc074f52a6ec56e51dd23f19e5eef5081bbb921 | 211d1ba503c3b7a537909c994d1fc585be08326b4a916917a8b3b7c8564f4a07 |

</details>
