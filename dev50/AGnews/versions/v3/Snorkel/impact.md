# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 50 |
| 投票变化样本 | 13654 | 16 |
| LF 覆盖 | 40804 → 46285 | 31 → 37 |
| LF 新增 / 丢失覆盖 | 6161 / 680 | 7 / 1 |
| 聚合输出 | 40804 → 46285 | 31 → 37 |
| 新增 / 丢失输出 | 6161 / 680 | 7 / 1 |
| 预测变化样本 | 8092 | 8 |
| 类别翻转 | 1251 | 0 |
| 投票未变但聚合预测变化 | 556 | 0 |
| LF 冲突 | 1503 → 2066 | 0 → 0 |
| 概率变化样本 | 46965 | 38 |
| 最大概率差的均值 | 0.101827 | 0.182894 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.00% | 70.00% |
| 全量 Macro-F1 | 70.92% | 78.63% |

验证集：修复 6 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_results | 9710 | 9 |
| lf_business_deals_regulation_lexicon | 2517 | 4 |
| lf_business_corporate_filing_structural | 2553 | 3 |
| lf_sports_offfield_transactions_structural | 347 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6165aaff4fc2b094bd536a8e2e90980348339768bf2758bc611e6c80189b0316 | 7318edca8e19a78e6323c7ba5250a956983e491efc3c207cbd80d3331f78a283 |
| results/lf_votes.csv | 33f0646528d626135526045d859e3860d5e1f44d26d293cf366b74bd2fa497ce | e16aed8486558578fbb5b3c4b5663c309e09e493df4563e3b5a63e78a3aa6382 |
| Snorkel/weak_labels.csv | f5788fc258f8316d63cd2bb6829354bae85abb67775a814d2d76488265ba3228 | 27bc27bc3f18ba312c48684ea07027bc31f5b11ecbb9b75df56056b3d0c7dc90 |

</details>
