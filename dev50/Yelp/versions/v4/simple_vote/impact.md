# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 50 |
| 投票变化样本 | 16838 | 28 |
| LF 覆盖 | 12582 → 19538 | 21 → 34 |
| LF 新增 / 丢失覆盖 | 7047 / 91 | 13 / 0 |
| 聚合输出 | 12302 → 18860 | 19 → 34 |
| 新增 / 丢失输出 | 6984 / 426 | 15 / 0 |
| 预测变化样本 | 7460 | 15 |
| 类别翻转 | 50 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 495 → 1531 | 2 → 0 |
| 概率变化样本 | 8071 | 15 |
| 最大概率差的均值 | 0.125520 | 0.150000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.00% | 64.00% |
| 全量 Macro-F1 | 50.93% | 75.91% |

验证集：修复 14 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_exclaim_enthusiasm | 339 | 2 |
| lf_neg_complaint_escalation | 5304 | 10 |
| lf_pos_warm_experience_lb | 10459 | 15 |
| lf_pos_recommend_revisit | 2937 | 9 |
| lf_neg_tail_verdict_lb | 2041 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8d8e84574288ca1fe6cec02556d83cf059c5c64ebc8b093172d5934774ec68f8 | 2fde1d6803d576b59ca8ae48b340aaf259181c25786e2dd7aa74f082bb89e45d |
| results/lf_votes.csv | 0fecc1a493b4333cd0d5fdd5d42fcfddefacc58f94d5f311c7b714671b8e7f00 | 133cfe0c0498aa682894a14f69b8976b9824fd868320bc6cd351d963604294c0 |
| simple_vote/weak_labels.csv | 2228031c7648b2dd2fa5de6f39c4770ff270dc19c3f40fb1ad3da7fc025c7fd1 | 0534f0a0234863979db0442a0df7887cb8038b2aeabd56256f41f0fa10e43586 |

</details>
