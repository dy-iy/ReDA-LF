# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1976 | 226 |
| LF 覆盖 | 1619 → 2865 | 186 → 322 |
| LF 新增 / 丢失覆盖 | 1246 / 0 | 136 / 0 |
| 聚合输出 | 1613 → 2842 | 185 → 319 |
| 新增 / 丢失输出 | 1244 / 15 | 135 / 1 |
| 预测变化样本 | 1259 | 136 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 40 | 1 → 4 |
| 概率变化样本 | 1274 | 136 |
| 最大概率差的均值 | 0.138690 | 0.135333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.00% | 63.20% |
| 全量 Macro-F1 | 68.87% | 83.17% |

验证集：修复 132 · 退化 1 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_lexicon_balance_personal | 1751 | 199 |
| lf_ham_placeholder_ltgt | 183 | 21 |
| lf_spam_media_download | 87 | 9 |
| lf_ham_plan_social | 138 | 19 |
| lf_spam_fake_intro | 4 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | c2cd40d717f1e9866dea1d323fa7b6193c384d24fedf3496827a394bc76fde45 | 02b4b147179220cb1ecc511d65d3ca7fc3aef93a048a1e58c1458b9ff1f145f3 |
| results/lf_votes.csv | eac9f0a5348010852df8e1a74b300cedc18aadd92c22171f84df2ea92f1ce492 | d279161a949a21719ed666719c017909af3c26ce522c412474f3c9abf398e550 |
| simple_vote/weak_labels.csv | d4c6c5757ec2a0d8c4ca390311ad89243cb4d360b25bfd2d7874b97dce7403dc | 9012d468f30d92128d22f8e29324a8e3e8e8162d30ac7fade2170c2a029cfdf8 |

</details>
