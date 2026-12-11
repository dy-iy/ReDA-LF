# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 7066 | 920 |
| LF 覆盖 | 8071 → 9579 | 1010 → 1209 |
| LF 新增 / 丢失覆盖 | 1508 / 0 | 199 / 0 |
| 聚合输出 | 7891 → 9366 | 976 → 1178 |
| 新增 / 丢失输出 | 1591 / 116 | 216 / 14 |
| 预测变化样本 | 1707 | 230 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 242 → 490 | 41 → 78 |
| 概率变化样本 | 1874 | 256 |
| 最大概率差的均值 | 0.043188 | 0.045947 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 33.36% | 40.52% |
| 全量 Macro-F1 | 47.02% | 54.68% |

验证集：修复 185 · 退化 6 · 新增误标 31


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_tail_net_verdict | 1582 | 219 |
| lf_neg_potential_failure | 675 | 100 |
| lf_pos_final_verdict | 1621 | 198 |
| lf_neg_deterrent_phrase | 1210 | 158 |
| lf_pos_enjoyment_tail | 3264 | 417 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4c20f7828ef6ad8d3f57b67540e7c68c1b670fd1f9d09aadb927e3cf3557390f | bdcd16220c097783ce0d9555f7096526c3c40668e5d2136fc85c2f1479ea81d2 |
| results/lf_votes.csv | f9cadb3521b378703a50fedc13868b2ee9fac1fd6db28e336bb75aa7b7625d19 | ce4e6279ca7f34d736e457e4f1d02dcef04a81d838404bd0e1d736db0dacb024 |
| simple_vote/weak_labels.csv | 9a6a450a7acc0e54ed108e1da2d14ad4bbad0c7c547d4afe64db48c7ef1f82db | 5f7628a50233f65c07f86e6e3385471153c7140d5472b497d9a0a932edecce64 |

</details>
