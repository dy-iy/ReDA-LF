# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1918 | 286 |
| LF 覆盖 | 288 → 2173 | 46 → 332 |
| LF 新增 / 丢失覆盖 | 1885 / 0 | 286 / 0 |
| 聚合输出 | 288 → 2173 | 46 → 332 |
| 新增 / 丢失输出 | 1885 / 0 | 286 / 0 |
| 预测变化样本 | 1935 | 290 |
| 类别翻转 | 50 | 4 |
| 投票未变但聚合预测变化 | 20 | 4 |
| LF 冲突 | 2 → 22 | 0 → 5 |
| 概率变化样本 | 2173 | 332 |
| 最大概率差的均值 | 0.026291 | 0.027437 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 0.80% | 12.75% |
| 全量 Macro-F1 | 1.03% | 14.91% |

验证集：修复 239 · 退化 0 · 新增误标 51


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_report | 1611 | 230 |
| lf_sexist_demeaning_trait | 315 | 58 |
| lf_sexist_generalized_negative | 28 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 0deb9e218e373260ed09df953b67e4b7d594c298cf8e1355a256ebdc81b0142c | 850a4855c432fe254957777157ed6936d69a233aa2385ef394347298261cdb6d |
| results/lf_votes.csv | f124034edee5f242c93cf3338d80f1de71b179a050f31cdc974cb2f897fda13f | a4d4dce63b93d06d135dbfa5e306d2f37cd6b4122a2295d48eef64c648fae9eb |
| Snorkel/weak_labels.csv | 25d6c1a224c1ed63699982d24d619be75fd453d55d4ab44368ab636985e4cfbc | 1b65913686fece75d8b527eff4325d7f4db28ddca3ed1cd09ec2aba8621bc899 |

</details>
