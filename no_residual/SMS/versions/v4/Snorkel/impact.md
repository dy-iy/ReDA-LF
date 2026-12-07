# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 325 | 48 |
| LF 覆盖 | 3456 → 3491 | 373 → 380 |
| LF 新增 / 丢失覆盖 | 35 / 0 | 7 / 0 |
| 聚合输出 | 3456 → 3491 | 373 → 380 |
| 新增 / 丢失输出 | 35 / 0 | 7 / 0 |
| 预测变化样本 | 36 | 7 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 12 → 14 | 1 → 2 |
| 概率变化样本 | 668 | 79 |
| 最大概率差的均值 | 0.002998 | 0.003307 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 74.00% | 75.40% |
| 全量 Macro-F1 | 88.00% | 88.53% |

验证集：修复 7 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_spam_promo_disclaimer | 69 | 14 |
| lf_ham_social_plan | 158 | 18 |
| lf_ham_reminder_request | 127 | 19 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f719c354fad817e31abbdca3e836c29cc71d3ff3a68452bec01664beddfaa0e0 | 1300aa4e560b474906c0a0644372bb2dcee16fcfe024bc36bb3f6b9f22257574 |
| results/lf_votes.csv | 30d8333f2346c7163b98d1af4379fb8d8accaee3dac0bb79c1bb0aa2e9ccb4d9 | 74cc8e98a7ac41e1b8edf4a11a4133d533a3fd16c5e41b9701012590368a8888 |
| Snorkel/weak_labels.csv | b4729ff402e51851dbcf3ba73308f79a109b7a47b86680f5e69f30f29414434f | 766a2e2fe44388470d5b953bb5b1f48fa463ee7d677c3ef2df8b495ed81172b8 |

</details>
