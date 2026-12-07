# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 123 | 46 |
| LF 覆盖 | 668 → 711 | 212 → 227 |
| LF 新增 / 丢失覆盖 | 43 / 0 | 15 / 0 |
| 聚合输出 | 668 → 711 | 212 → 227 |
| 新增 / 丢失输出 | 43 / 0 | 15 / 0 |
| 预测变化样本 | 44 | 15 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 8 | 2 → 3 |
| 概率变化样本 | 351 | 117 |
| 最大概率差的均值 | 0.019733 | 0.026378 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.53% | 72.08% |
| 全量 Macro-F1 | 80.49% | 83.54% |

验证集：修复 14 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_investor_holding_loss_lexicon | 93 | 39 |
| lf_content_meta_discussion | 36 | 7 |
| lf_crypto_bearish_debate_lexicon | 6 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 657a58fdaeef90dcb85efb63992a16541f4f0f5d6b24abd8f99b53372212ff91 | 4c0a295e9db1aaf646c52ceed3c9005474f35f6790f6bff2dac1a83ffae65087 |
| results/lf_votes.csv | cd509400a6306999eca8ca899da4e42c050bd3361296e0477ca9cac88c1d7286 | 887bee349c27b1c65e10547449c3d70f08c4c2fd9cf65f5f8d562ba7f672328e |
| Snorkel/weak_labels.csv | 056bfc95b0e38661779a84f0e72c3074cb77e6a71c31fd803da819f5afb4f329 | 3cdcab58faf4b0dfaa5e707bc33f491b3ded6a6e1a8a2b08ad5aa4c1a507b20e |

</details>
