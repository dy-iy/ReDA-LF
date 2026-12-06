# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 200 |
| 投票变化样本 | 12406 | 40 |
| LF 覆盖 | 41179 → 45908 | 91 → 107 |
| LF 新增 / 丢失覆盖 | 5075 / 346 | 20 / 4 |
| 聚合输出 | 40069 → 44652 | 91 → 106 |
| 新增 / 丢失输出 | 5556 / 973 | 20 / 5 |
| 预测变化样本 | 6595 | 25 |
| 类别翻转 | 66 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1667 → 2418 | 0 → 1 |
| 概率变化样本 | 7167 | 25 |
| 最大概率差的均值 | 0.048868 | 0.092500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.00% | 49.00% |
| 全量 Macro-F1 | 53.32% | 62.87% |

验证集：修复 18 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 595 | 4 |
| lf_world_nuclear_diplomacy | 759 | 8 |
| lf_business_market_lexicon_balance | 8688 | 23 |
| lf_business_corporate_legal | 1960 | 6 |
| lf_scitech_research_discovery | 1103 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 3a2cded8d70e241b72f6adcabc6107900bcfb2057087707e5b55d4bc743e9dec | fec5d10c8e735d51129c3785e563f66e3eacb02974b87bbc67420c87f7bee551 |
| results/lf_votes.csv | 5e1439148ca764eeff4b56c82a6e062f9488a347bde305fc6767a055ffe2afcf | 3e61d2d5f999b42285c2a0b3e11d2f9132bc541043d9c9873caa2068ff2154ab |
| simple_vote/weak_labels.csv | 72c6f5475dbfa04984401345ac1770e99e506258b0008926c323ec3bf9361084 | 36ff6fa2d5f841bd472cd230991aabfb3a10fa2a29b22a9cfd96b0c339236f38 |

</details>
