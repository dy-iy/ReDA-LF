# v6 → v7 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 10639 | 1403 |
| LF 覆盖 | 20704 → 21604 | 2675 → 2788 |
| LF 新增 / 丢失覆盖 | 900 / 0 | 113 / 0 |
| 聚合输出 | 19872 → 20738 | 2579 → 2692 |
| 新增 / 丢失输出 | 1162 / 296 | 140 / 27 |
| 预测变化样本 | 1463 | 168 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2653 → 3139 | 336 → 389 |
| 概率变化样本 | 2879 | 360 |
| 最大概率差的均值 | 0.023941 | 0.023399 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.79% | 64.29% |
| 全量 Macro-F1 | 73.06% | 74.69% |

验证集：修复 108 · 退化 13 · 新增误标 33


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_redirect_pattern | 1991 | 245 |
| lf_neg_wait_service_lexicon | 975 | 114 |
| lf_neg_lukewarm_disappoint | 1436 | 201 |
| lf_pos_experience_praise | 6553 | 878 |
| lf_pos_exceeded_hype | 1223 | 168 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 99cd20640d60f87907b640b23b942280e1652b462efc7e95a87892fe980ccede | 95052876cdcd7d9a50f42a93790661ec7c1486f0ce963672fa5f6b88242f4a72 |
| results/lf_votes.csv | 75c18e7275ca18f3a8defd6c8ebde52320fc8bb9e431a0bc347184af16f8d393 | a03c96504ea964b4b7ae88d4fbf715d05f61fcfc02d9183393e37894a7eebecf |
| simple_vote/weak_labels.csv | 2e7d3d6bf86a520e1363c7bd2fbe2f0e1f410e7970ccdb52d4f6192037ff480c | 9c22e8bab2bda6c2dfa873e3d7aa66b5b6be0d5dc9c76d40071010023b5af9a5 |

</details>
