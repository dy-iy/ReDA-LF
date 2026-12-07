# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1976 | 226 |
| LF 覆盖 | 1619 → 2865 | 186 → 322 |
| LF 新增 / 丢失覆盖 | 1246 / 0 | 136 / 0 |
| 聚合输出 | 1619 → 2865 | 186 → 322 |
| 新增 / 丢失输出 | 1246 / 0 | 136 / 0 |
| 预测变化样本 | 1277 | 137 |
| 类别翻转 | 31 | 1 |
| 投票未变但聚合预测变化 | 6 | 0 |
| LF 冲突 | 7 → 40 | 1 → 4 |
| 概率变化样本 | 2699 | 305 |
| 最大概率差的均值 | 0.051400 | 0.048557 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 37.20% | 63.60% |
| 全量 Macro-F1 | 69.00% | 83.63% |

验证集：修复 133 · 退化 1 · 新增误标 4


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
| Snorkel/metrics.json | e0aa4844af495aa9589a68c08541987e9050412162fceda788f3422a4dbef65b | c1279bd4851f8159b3b49ef1c7d71749ef8d905a827bef3d32ba6ec09ccd3422 |
| results/lf_votes.csv | eac9f0a5348010852df8e1a74b300cedc18aadd92c22171f84df2ea92f1ce492 | d279161a949a21719ed666719c017909af3c26ce522c412474f3c9abf398e550 |
| Snorkel/weak_labels.csv | bdbb6be0a95200381c8be99f420520686512ae1a7a78afb2de050d4d6f61a512 | 0a5d0dd4971716fa9434fd9e161e294dfa552800fecfecf9a07df049e8eb931f |

</details>
