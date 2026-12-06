# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 200 |
| 投票变化样本 | 5852 | 15 |
| LF 覆盖 | 45908 → 43857 | 107 → 104 |
| LF 新增 / 丢失覆盖 | 316 / 2367 | 3 / 6 |
| 聚合输出 | 44652 → 42785 | 106 → 103 |
| 新增 / 丢失输出 | 533 / 2400 | 3 / 6 |
| 预测变化样本 | 2936 | 9 |
| 类别翻转 | 3 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2418 → 2171 | 1 → 1 |
| 概率变化样本 | 3187 | 9 |
| 最大概率差的均值 | 0.022622 | 0.033750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.00% | 49.50% |
| 全量 Macro-F1 | 62.87% | 64.57% |

验证集：修复 3 · 退化 2 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_technology_science | 2138 | 2 |
| lf_sports_team_lexicon | 2287 | 7 |
| lf_scitech_discovery_lexicon | 1030 | 2 |
| lf_business_retail_labor | 1083 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | fec5d10c8e735d51129c3785e563f66e3eacb02974b87bbc67420c87f7bee551 | cf0dc7c1c53d7297ea2df2a5285b237d95d18941fa63228a5240f9bccc0bc47f |
| results/lf_votes.csv | 3e61d2d5f999b42285c2a0b3e11d2f9132bc541043d9c9873caa2068ff2154ab | 3a7c603f59b6e5f614f041348c236fae0018a011624535a795c84922197b86d5 |
| simple_vote/weak_labels.csv | 36ff6fa2d5f841bd472cd230991aabfb3a10fa2a29b22a9cfd96b0c339236f38 | 1a3139641123db4d1c5d78cd73284365a54acefe8edc87ec723bfb57412f3999 |

</details>
