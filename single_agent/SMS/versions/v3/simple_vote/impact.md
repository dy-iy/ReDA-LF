# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 3128 | 335 |
| LF 覆盖 | 1440 → 4164 | 176 → 454 |
| LF 新增 / 丢失覆盖 | 2739 / 15 | 284 / 6 |
| 聚合输出 | 1437 → 4149 | 174 → 454 |
| 新增 / 丢失输出 | 2732 / 20 | 286 / 6 |
| 预测变化样本 | 2767 | 296 |
| 类别翻转 | 15 | 4 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 3 → 18 | 2 → 0 |
| 概率变化样本 | 2767 | 296 |
| 最大概率差的均值 | 0.304091 | 0.300000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.80% | 90.40% |
| 全量 Macro-F1 | 65.38% | 95.62% |

验证集：修复 288 · 退化 5 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_free_offer | 52 | 7 |
| lf_stop | 42 | 3 |
| lf_short_reply | 2916 | 317 |
| lf_family | 159 | 20 |
| lf_meeting | 512 | 62 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | beb6d363bd9b5b83028a743989318aaadfd395c74406645609f368b2dfedc8c7 | 7744ea4524bd6da1d3c3617a60c89af0f8747782f088b818cf2fed8734af343f |
| results/lf_votes.csv | 4cea983c1dd2c40b74c44b7c6d4f3e86d23aeb7427719cf3ee490d0e7b1bcfc1 | 15c4895b4e59ab2efd5194c8cb2bd9f156cdf489d11d73708991b1d560feedc9 |
| simple_vote/weak_labels.csv | 277da5a0c0c0d7aeea8ff94312ef4ed13d19f10f3118b3eb76ee0cb7fb5d24b8 | 3c591ba6a7ea4c287bf559090a3fcb09e3d792bb385e6071a3c355457231b4bf |

</details>
