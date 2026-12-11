# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10221 | 1402 |
| LF 覆盖 | 15976 → 18462 | 2035 → 2367 |
| LF 新增 / 丢失覆盖 | 2495 / 9 | 334 / 2 |
| 聚合输出 | 15489 → 17849 | 1985 → 2288 |
| 新增 / 丢失输出 | 2667 / 307 | 350 / 47 |
| 预测变化样本 | 2978 | 397 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 659 → 1098 | 72 → 142 |
| 概率变化样本 | 3207 | 431 |
| 最大概率差的均值 | 0.048542 | 0.052018 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 46.26% | 52.76% |
| 全量 Macro-F1 | 58.83% | 63.20% |

验证集：修复 269 · 退化 22 · 新增误标 81


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_return | 67 | 14 |
| lf_pos_tail_recommend | 8684 | 1177 |
| lf_neg_letdown_hype | 653 | 117 |
| lf_neg_wait_fail | 775 | 107 |
| lf_pos_short_verdict | 976 | 131 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9d054cb6b7b2790e29b83b21e73792836337865de3167708116a67823b8a9261 | 835f5d6c1ecaa668089328d056ca631891552b2c3d00297dbba34b59ecf2c5d8 |
| results/lf_votes.csv | 70c7a42c3256c539d7e7c4e8723ddf95b1a5f5c061ba6fc36528def17a02e361 | 6abbf403b8bb434a393f49f62ac9bb45b40800dd4bf1efd880a3d045470a8964 |
| simple_vote/weak_labels.csv | 66bb3a918ec72b49bce50b55a27f5c48c22b83ccc55d5daf6bee81b1e64a06e4 | bda109702417c5b2fcb6e1d23fc074f52a6ec56e51dd23f19e5eef5081bbb921 |

</details>
