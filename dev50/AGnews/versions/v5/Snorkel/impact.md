# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 50 |
| 投票变化样本 | 10979 | 9 |
| LF 覆盖 | 52069 → 48311 | 41 → 43 |
| LF 新增 / 丢失覆盖 | 412 / 4170 | 2 / 0 |
| 聚合输出 | 52069 → 48311 | 41 → 43 |
| 新增 / 丢失输出 | 412 / 4170 | 2 / 0 |
| 预测变化样本 | 5286 | 2 |
| 类别翻转 | 704 | 0 |
| 投票未变但聚合预测变化 | 96 | 0 |
| LF 冲突 | 6228 → 2327 | 5 → 0 |
| 概率变化样本 | 45580 | 34 |
| 最大概率差的均值 | 0.031439 | 0.063057 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 78.00% | 82.00% |
| 全量 Macro-F1 | 84.71% | 87.77% |

验证集：修复 2 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_macro_central_bank_lexicon | 10206 | 7 |
| lf_sci_tech_policy_digital_rights | 348 | 1 |
| lf_sci_historical_archaeology_research | 450 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 1bf0629de754cfe7fe47a2c94f6013256c56c9ce8affaafe40fb3782db96f29b | e29ffb21dc8026faa9d8a824727b4eb2c84ef83f670c8d357e65c248f412f3f6 |
| results/lf_votes.csv | 28ccbf69d62da8448fcc03e95c0baeb37944c0f3c0940b5f73c8ce671d35ce75 | 3b9b18c660087808e4a10d6b03e3b9ef14cbec513c944342c827e02bfdf4fe21 |
| Snorkel/weak_labels.csv | b3bc75b1149f9b44764695a7fa30b948bd1a5310fec3d62e2b8082cb2ec44939 | 6a8f2ea2236966bc39980179ec01adcf4fc4dcb5e3c90e74baddef65ed47b3bb |

</details>
