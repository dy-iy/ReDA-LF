# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 200 |
| 投票变化样本 | 23108 | 58 |
| LF 覆盖 | 30003 → 41179 | 59 → 91 |
| LF 新增 / 丢失覆盖 | 11370 / 194 | 34 / 2 |
| 聚合输出 | 29241 → 40069 | 59 → 91 |
| 新增 / 丢失输出 | 11520 / 692 | 34 / 2 |
| 预测变化样本 | 12295 | 36 |
| 类别翻转 | 83 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 779 → 1667 | 0 → 0 |
| 概率变化样本 | 12780 | 36 |
| 最大概率差的均值 | 0.094100 | 0.135000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 24.50% | 40.00% |
| 全量 Macro-F1 | 36.65% | 53.32% |

验证集：修复 31 · 退化 0 · 新增误标 3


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
| simple_vote/metrics.json | 51eed86cf85cf93406a51d3a9b5a8361be0f5101e6e9b85e302ddcf737eafcc6 | 3a2cded8d70e241b72f6adcabc6107900bcfb2057087707e5b55d4bc743e9dec |
| results/lf_votes.csv | 32144631d9ad1a16e31397bb3826a435bd1ef1adfa739320e62ea717d2455fad | 5e1439148ca764eeff4b56c82a6e062f9488a347bde305fc6767a055ffe2afcf |
| simple_vote/weak_labels.csv | 1f3254be2eb521c44d70b53ce94eeaad252f3f8d42d5d946bd13f0bae16379fb | 72c6f5475dbfa04984401345ac1770e99e506258b0008926c323ec3bf9361084 |

</details>
