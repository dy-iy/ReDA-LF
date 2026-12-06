# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 50 |
| 投票变化样本 | 11308 | 30 |
| LF 覆盖 | 2815 → 11938 | 9 → 33 |
| LF 新增 / 丢失覆盖 | 9145 / 22 | 24 / 0 |
| 聚合输出 | 2815 → 11938 | 9 → 33 |
| 新增 / 丢失输出 | 9145 / 22 | 24 / 0 |
| 预测变化样本 | 9222 | 25 |
| 类别翻转 | 55 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 380 | 1 → 3 |
| 概率变化样本 | 11960 | 33 |
| 最大概率差的均值 | 0.170332 | 0.199719 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 14.00% | 62.00% |
| 全量 Macro-F1 | 23.79% | 73.74% |

验证集：修复 24 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_recommendation | 331 | 1 |
| lf_struct_final_sentence_verdict | 9990 | 26 |
| lf_pat_neg_verdict_phrase | 1525 | 6 |
| lf_lb_neg_net_tail | 1554 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 12d7ac99631bd256a3574fa538191afe8cb6bce65f21b547dbc69ed72d334d92 | f4005322c09870b82f7a5e3f5b13eef9c9ce650f18167ca514c685aa5609de16 |
| results/lf_votes.csv | 4eccf2e0cc312343b60dee27ec7bef1678dad2d869c37b7ffef1c69736c46cf6 | 331a7d43829e2d6a492a597ff20ae11bed4fb48958b4a7cdddb98e7765518433 |
| Snorkel/weak_labels.csv | 2169a7bf1a97b1401e705e6b50115ac31fbf5d35210b765d95cfcac6580b6174 | 9ac3ac53c3498766970c98f7103962f3f55d0dd27afbcae050ec7bc7d1e3fc0b |

</details>
