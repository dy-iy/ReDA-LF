# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 50 |
| 投票变化样本 | 224 | 10 |
| LF 覆盖 | 752 → 777 | 43 → 45 |
| LF 新增 / 丢失覆盖 | 25 / 0 | 2 / 0 |
| 聚合输出 | 752 → 777 | 43 → 45 |
| 新增 / 丢失输出 | 25 / 0 | 2 / 0 |
| 预测变化样本 | 25 | 2 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 199 → 212 | 8 → 8 |
| 概率变化样本 | 463 | 28 |
| 最大概率差的均值 | 0.022090 | 0.029100 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.00% | 80.00% |
| 全量 Macro-F1 | 81.53% | 84.03% |

验证集：修复 2 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_thirdparty_trader_help_praise | 175 | 8 |
| lf_scam_skeptic_without_endorsement | 49 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5e452854c48da6e6bd84526fc76b21663205629a52c30f57f17d4ead5aed338e | 8fe03416ae6bfc8ed1f606976b8f6c945c30e3293fd19a043aeeb3dced47a486 |
| results/lf_votes.csv | 5fb48761e761b02755390bff2a39cb4cc2eda076154f6b6b04e177567c956b37 | 40394d5f12ddf2c9752004daebd5dbfc6f629d7ed2a4df25487cb5e677f17288 |
| Snorkel/weak_labels.csv | 5840a074a4c8181e491a14168b09cb1b2dcee2d6afc703dd5a47e8b92b8901a7 | 301f16e81227ce9fb48cfbcfb91fafdb88a5045cb7fef82ae88021fe7dcc57ed |

</details>
