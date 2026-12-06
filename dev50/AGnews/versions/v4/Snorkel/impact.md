# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 50 |
| 投票变化样本 | 14061 | 11 |
| LF 覆盖 | 46285 → 52069 | 37 → 41 |
| LF 新增 / 丢失覆盖 | 5784 / 0 | 4 / 0 |
| 聚合输出 | 46285 → 52069 | 37 → 41 |
| 新增 / 丢失输出 | 5784 / 0 | 4 / 0 |
| 预测变化样本 | 6533 | 4 |
| 类别翻转 | 749 | 0 |
| 投票未变但聚合预测变化 | 75 | 0 |
| LF 冲突 | 2066 → 6228 | 0 → 5 |
| 概率变化样本 | 45434 | 34 |
| 最大概率差的均值 | 0.038112 | 0.052231 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 70.00% | 78.00% |
| 全量 Macro-F1 | 78.63% | 84.71% |

验证集：修复 4 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_macro_central_bank_lexicon | 11324 | 7 |
| lf_sci_tech_space_aviation_structural | 1693 | 2 |
| lf_sci_tech_biomed_research_lexicon | 1354 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 7318edca8e19a78e6323c7ba5250a956983e491efc3c207cbd80d3331f78a283 | 1bf0629de754cfe7fe47a2c94f6013256c56c9ce8affaafe40fb3782db96f29b |
| results/lf_votes.csv | e16aed8486558578fbb5b3c4b5663c309e09e493df4563e3b5a63e78a3aa6382 | 28ccbf69d62da8448fcc03e95c0baeb37944c0f3c0940b5f73c8ce671d35ce75 |
| Snorkel/weak_labels.csv | 27bc27bc3f18ba312c48684ea07027bc31f5b11ecbb9b75df56056b3d0c7dc90 | b3bc75b1149f9b44764695a7fa30b948bd1a5310fec3d62e2b8082cb2ec44939 |

</details>
