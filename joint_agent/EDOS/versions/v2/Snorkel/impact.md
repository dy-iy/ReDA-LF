# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1284 | 182 |
| LF 覆盖 | 288 → 1558 | 46 → 227 |
| LF 新增 / 丢失覆盖 | 1270 / 0 | 181 / 0 |
| 聚合输出 | 288 → 1558 | 46 → 227 |
| 新增 / 丢失输出 | 1270 / 0 | 181 / 0 |
| 预测变化样本 | 1276 | 184 |
| 类别翻转 | 6 | 3 |
| 投票未变但聚合预测变化 | 4 | 2 |
| LF 冲突 | 2 → 6 | 0 → 0 |
| 概率变化样本 | 1558 | 227 |
| 最大概率差的均值 | 0.017411 | 0.017574 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 0.80% | 9.40% |
| 全量 Macro-F1 | 1.03% | 11.26% |

验证集：修复 172 · 退化 0 · 新增误标 12


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_res_zero_informational_url | 1244 | 178 |
| lf_res_one_generalized_negative | 20 | 3 |
| lf_res_zero_condemn_sexism | 29 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0deb9e218e373260ed09df953b67e4b7d594c298cf8e1355a256ebdc81b0142c | 6d7877b12811ce90671049ff2c9f9b7119197601ce4436762a30b711629f2d4c |
| results/lf_votes.csv | f124034edee5f242c93cf3338d80f1de71b179a050f31cdc974cb2f897fda13f | c8ef7422cd57a34f8e4b8cfd998481be9a9a358d5eaa1e59985b063769ab105c |
| Snorkel/weak_labels.csv | 25d6c1a224c1ed63699982d24d619be75fd453d55d4ab44368ab636985e4cfbc | 1993e01a6ce69c06205cb73e4edc1054d58345c8efe0c0ff8bfbe69856c2564d |

</details>
