# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 50 |
| 投票变化样本 | 24565 | 25 |
| LF 覆盖 | 30003 → 40804 | 19 → 31 |
| LF 新增 / 丢失覆盖 | 11406 / 605 | 13 / 1 |
| 聚合输出 | 30003 → 40804 | 19 → 31 |
| 新增 / 丢失输出 | 11406 / 605 | 13 / 1 |
| 预测变化样本 | 12715 | 14 |
| 类别翻转 | 704 | 0 |
| 投票未变但聚合预测变化 | 91 | 0 |
| LF 冲突 | 779 → 1503 | 0 → 0 |
| 概率变化样本 | 41409 | 32 |
| 最大概率差的均值 | 0.162615 | 0.252864 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 34.00% | 58.00% |
| 全量 Macro-F1 | 48.70% | 70.92% |

验证集：修复 12 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_earnings | 1792 | 2 |
| lf_sports_league_role | 3761 | 6 |
| lf_business_market_lexicon | 6591 | 6 |
| lf_sci_research_lexicon | 4985 | 4 |
| lf_world_diplomacy_lexicon | 8669 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 28efb6f06d96cb85be6a03c6bc29db0033ee474b3d1f0374a0ab45b7b04d1ae2 | 6165aaff4fc2b094bd536a8e2e90980348339768bf2758bc611e6c80189b0316 |
| results/lf_votes.csv | b8cfc48fcceca733eba11b6f18fba4e0681cd73765c3157e3ff6248eb873f136 | 33f0646528d626135526045d859e3860d5e1f44d26d293cf366b74bd2fa497ce |
| Snorkel/weak_labels.csv | 713c6fe3e07642118f13e4e01afd74915f6ed79ede6f4c3ffbf1e79b11ec3ae9 | f5788fc258f8316d63cd2bb6829354bae85abb67775a814d2d76488265ba3228 |

</details>
