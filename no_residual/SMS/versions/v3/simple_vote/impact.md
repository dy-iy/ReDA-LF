# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1369 | 121 |
| LF 覆盖 | 3278 → 3456 | 350 → 373 |
| LF 新增 / 丢失覆盖 | 178 / 0 | 23 / 0 |
| 聚合输出 | 3268 → 3446 | 349 → 372 |
| 新增 / 丢失输出 | 179 / 1 | 23 / 0 |
| 预测变化样本 | 180 | 23 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 11 → 12 | 1 → 1 |
| 概率变化样本 | 180 | 23 |
| 最大概率差的均值 | 0.019616 | 0.023000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 69.20% | 73.80% |
| 全量 Macro-F1 | 84.54% | 87.92% |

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
| simple_vote/metrics.json | 2d76cd16ad15b5cab3f437e0fdfbad17363d4b4ce04a71bacd91fa9d0cd54f11 | 817d8fde6f44498eb8ab450d5dcec1321bf6209367afd466df3740c8ce5ec270 |
| results/lf_votes.csv | 2449e3d9ea5a7b61f167d609fc1979a99c63b4d14a23955bec138ad70afdf827 | 30d8333f2346c7163b98d1af4379fb8d8accaee3dac0bb79c1bb0aa2e9ccb4d9 |
| simple_vote/weak_labels.csv | 559e29c0907ba730915d5b88a1a335fad02f3d3cdb02fa4772fc181935162c54 | 7d12f2ef150111c94f530dbfd3657c08b4101ac48f771c4dbbb09301301bc341 |

</details>
