# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 12264 | 1577 |
| LF 覆盖 | 5373 → 13941 | 762 → 1783 |
| LF 新增 / 丢失覆盖 | 8568 / 0 | 1021 / 0 |
| 聚合输出 | 5373 → 13941 | 762 → 1783 |
| 新增 / 丢失输出 | 8568 / 0 | 1021 / 0 |
| 预测变化样本 | 8726 | 1034 |
| 类别翻转 | 158 | 13 |
| 投票未变但聚合预测变化 | 31 | 4 |
| LF 冲突 | 110 → 574 | 11 → 70 |
| 概率变化样本 | 13941 | 1783 |
| 最大概率差的均值 | 0.158827 | 0.159101 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.16% | 41.50% |
| 全量 Macro-F1 | 29.55% | 55.40% |

验证集：修复 891 · 退化 4 · 新增误标 143


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_weighted | 6533 | 849 |
| lf_neg_dismissal_pattern | 2886 | 363 |
| lf_neg_lexicon_weighted | 1957 | 225 |
| lf_pos_endorsement_pattern | 3230 | 484 |
| lf_neg_service_friction | 628 | 77 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fcffa1b419d04729ac3eb29ae6013c25d12bd2664ef07f486b2e4d0ea271b79d | 6e72348bef6afa2a4d71d2d87d9733d3e53f52da1dccf8c9f96b3208239c543e |
| results/lf_votes.csv | 34393926447381486ccd10e0d36242871bf362ba592b2a04d00cdb620f90fcb5 | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 |
| Snorkel/weak_labels.csv | 22130cbb532df34085eb70cc6ba25ca8a885d584bcd4d0f1ee9cb694a29f75bd | 16feff5140b03bb5a1398259e2bc00afe24abf777b6e7801a411a0e06715a589 |

</details>
