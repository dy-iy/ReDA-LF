# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 200 |
| 投票变化样本 | 23108 | 58 |
| LF 覆盖 | 30003 → 41179 | 59 → 91 |
| LF 新增 / 丢失覆盖 | 11370 / 194 | 34 / 2 |
| 聚合输出 | 30003 → 41179 | 59 → 91 |
| 新增 / 丢失输出 | 11370 / 194 | 34 / 2 |
| 预测变化样本 | 14203 | 38 |
| 类别翻转 | 2639 | 2 |
| 投票未变但聚合预测变化 | 2021 | 2 |
| LF 冲突 | 779 → 1667 | 0 → 0 |
| 概率变化样本 | 41373 | 93 |
| 最大概率差的均值 | 0.170677 | 0.183851 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.50% | 40.00% |
| 全量 Macro-F1 | 36.65% | 53.22% |

验证集：修复 32 · 退化 1 · 新增误标 4


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_technology_computing | 1067 | 3 |
| lf_sports_team_lexicon | 7544 | 29 |
| lf_business_finance_lexicon | 5155 | 11 |
| lf_scitech_tech_lexicon | 9939 | 13 |
| lf_business_macro_lexicon | 1787 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 8baf20abe9dc4cfa9a6510b25793440291749e846dea4d55b7fbe52e8ba8602e | 9ca30648aaa6f840cb82a25f11f83cfb730ef13a0ec9347e24ec7a91402f9d4c |
| results/lf_votes.csv | 32144631d9ad1a16e31397bb3826a435bd1ef1adfa739320e62ea717d2455fad | 5e1439148ca764eeff4b56c82a6e062f9488a347bde305fc6767a055ffe2afcf |
| Snorkel/weak_labels.csv | 4944ad5e2004face830bfd4319ff22a1cbe2a7f2486258dc6fdd7388ea862346 | 8a5f8a735042940819cd85141f308f7c71c262c874a1dc4a48481584d0fa52bc |

</details>
