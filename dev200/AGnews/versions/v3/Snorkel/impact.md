# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 200 |
| 投票变化样本 | 12406 | 40 |
| LF 覆盖 | 41179 → 45908 | 91 → 107 |
| LF 新增 / 丢失覆盖 | 5075 / 346 | 20 / 4 |
| 聚合输出 | 41179 → 45908 | 91 → 107 |
| 新增 / 丢失输出 | 5075 / 346 | 20 / 4 |
| 预测变化样本 | 6448 | 24 |
| 类别翻转 | 1027 | 0 |
| 投票未变但聚合预测变化 | 281 | 0 |
| LF 冲突 | 1667 → 2418 | 0 → 1 |
| 概率变化样本 | 46253 | 111 |
| 最大概率差的均值 | 0.070929 | 0.100986 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.00% | 48.50% |
| 全量 Macro-F1 | 53.22% | 61.62% |

验证集：修复 17 · 退化 0 · 新增误标 3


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
| Snorkel/metrics.json | 9ca30648aaa6f840cb82a25f11f83cfb730ef13a0ec9347e24ec7a91402f9d4c | 1cd56ec34cb6f355e3ac9272ad83a3b004b5264442cd507b72bf4c92100e4c19 |
| results/lf_votes.csv | 5e1439148ca764eeff4b56c82a6e062f9488a347bde305fc6767a055ffe2afcf | 3e61d2d5f999b42285c2a0b3e11d2f9132bc541043d9c9873caa2068ff2154ab |
| Snorkel/weak_labels.csv | 8a5f8a735042940819cd85141f308f7c71c262c874a1dc4a48481584d0fa52bc | 8a8a65680b17fdc9a6560af03ea3c9be4b6db29e01943b0a285e7e9cb082b90e |

</details>
