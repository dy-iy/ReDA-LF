# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 6499 | 816 |
| LF 覆盖 | 2815 → 8071 | 337 → 1010 |
| LF 新增 / 丢失覆盖 | 5256 / 0 | 673 / 0 |
| 聚合输出 | 2771 → 7891 | 324 → 976 |
| 新增 / 丢失输出 | 5208 / 88 | 662 / 10 |
| 预测变化样本 | 5303 | 672 |
| 类别翻转 | 7 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 242 | 13 → 41 |
| 概率变化样本 | 5334 | 675 |
| 最大概率差的均值 | 0.132725 | 0.134300 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.68% | 33.36% |
| 全量 Macro-F1 | 20.68% | 47.02% |

验证集：修复 549 · 退化 7 · 新增误标 113


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_lexicon_balance | 4523 | 576 |
| lf_neg_lexicon_balance | 942 | 132 |
| lf_neg_verdict_imperative | 694 | 86 |
| lf_neg_critique_cluster | 288 | 33 |
| lf_pos_praise_cluster | 842 | 114 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 214c580283b09988f1e51972bcc8037c0a03f13d05c054b39110d415c40fccea | 4c20f7828ef6ad8d3f57b67540e7c68c1b670fd1f9d09aadb927e3cf3557390f |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | f9cadb3521b378703a50fedc13868b2ee9fac1fd6db28e336bb75aa7b7625d19 |
| simple_vote/weak_labels.csv | 5b194fca1e687d65a15177fd30f3f038d89604534fe7ff0cef1f4bf84630c113 | 9a6a450a7acc0e54ed108e1da2d14ad4bbad0c7c547d4afe64db48c7ef1f82db |

</details>
