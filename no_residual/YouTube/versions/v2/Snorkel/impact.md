# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 625 | 64 |
| LF 覆盖 | 464 → 797 | 37 → 73 |
| LF 新增 / 丢失覆盖 | 333 / 0 | 36 / 0 |
| 聚合输出 | 464 → 797 | 37 → 73 |
| 新增 / 丢失输出 | 333 / 0 | 36 / 0 |
| 预测变化样本 | 360 | 38 |
| 类别翻转 | 27 | 2 |
| 投票未变但聚合预测变化 | 1 | 0 |
| LF 冲突 | 1 → 46 | 0 → 2 |
| 概率变化样本 | 797 | 73 |
| 最大概率差的均值 | 0.142786 | 0.169750 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 60.00% |
| 全量 Macro-F1 | 45.91% | 74.68% |

验证集：修复 37 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_praise_approval | 254 | 35 |
| lf_engagement_bait_cta | 329 | 22 |
| lf_long_promo_boilerplate | 152 | 13 |
| lf_social_recruit_spam | 53 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | fff7658bfd5e854a4727bf7fabda319bd1178ed2e383a74cc8539878f450d2c7 | fccc7cfd9796af31f062f8c18fa58f93015b2f54b6dc72d4093d92a67680f63c |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | a322a9edf55d59e480e4c40ba4dc4fb2df4724d7fb72bfce2aa8988714886a0e |
| Snorkel/weak_labels.csv | ca182259416c543366779ef373d06cebb92fb825263967d85341ceea07e94db1 | 5d90e860ae65f7d596202158da06f81af12afd989eb9795ca14c2c0c592ba094 |

</details>
