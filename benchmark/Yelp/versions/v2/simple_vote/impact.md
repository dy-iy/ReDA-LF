# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 12264 | 1577 |
| LF 覆盖 | 5373 → 13941 | 762 → 1783 |
| LF 新增 / 丢失覆盖 | 8568 / 0 | 1021 / 0 |
| 聚合输出 | 5275 → 13587 | 751 → 1740 |
| 新增 / 丢失输出 | 8432 / 120 | 996 / 7 |
| 预测变化样本 | 8567 | 1004 |
| 类别翻转 | 15 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 110 → 574 | 11 → 70 |
| 概率变化样本 | 8690 | 1024 |
| 最大概率差的均值 | 0.141344 | 0.133333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 18.13% | 41.03% |
| 全量 Macro-F1 | 29.59% | 55.10% |

验证集：修复 875 · 退化 5 · 新增误标 122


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
| simple_vote/metrics.json | 663630b91c56d1e39589f4680ad5b99a080691bdef94b3d99fafd33596c94bee | 9457bb49b8e35eb1fbda030d2f11c406539a8f3331fb61d665ae0009b9876f3d |
| results/lf_votes.csv | 34393926447381486ccd10e0d36242871bf362ba592b2a04d00cdb620f90fcb5 | f2d4e283b6ca914dc19eaaad78ef2499664d77eaba0eb9edf19ab1a2d8fad6e2 |
| simple_vote/weak_labels.csv | 91d06406978ed685214059cc55506e9a4f7ca97082e178196f139a587e0eabbd | 6fb5166b7010a8ff97ece2e9a81efe79347e32875bac16be66326e6ca29aa7a8 |

</details>
