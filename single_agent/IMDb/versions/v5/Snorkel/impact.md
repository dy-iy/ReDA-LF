# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 1148 | 159 |
| LF 覆盖 | 7230 → 7665 | 947 → 995 |
| LF 新增 / 丢失覆盖 | 435 / 0 | 48 / 0 |
| 聚合输出 | 7230 → 7665 | 947 → 995 |
| 新增 / 丢失输出 | 435 / 0 | 48 / 0 |
| 预测变化样本 | 525 | 67 |
| 类别翻转 | 90 | 19 |
| 投票未变但聚合预测变化 | 34 | 6 |
| LF 冲突 | 479 → 542 | 62 → 75 |
| 概率变化样本 | 6707 | 877 |
| 最大概率差的均值 | 0.021114 | 0.023180 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 31.88% | 34.08% |
| 全量 Macro-F1 | 46.15% | 48.75% |

验证集：修复 60 · 退化 5 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_low_rating_verdict | 37 | 3 |
| lf_positive_high_rating_verdict | 6 | 0 |
| lf_negative_boredom_verdict | 259 | 33 |
| lf_negative_skip_or_save | 794 | 116 |
| lf_positive_entertaining_verdict | 81 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 1383715560803f3cba0fd97f4afd7859706dbae5db62533dc971dc50c775d287 | 41df1b05f579046561191ee917d861a23fb894fd621161f36fec47eb495b2262 |
| results/lf_votes.csv | 8dd6e389d472cc1d4c90ff80f422400d0ff11e8be8954e96a806cc77352183b9 | 34fc07a659c4f1b4df737fc97e941c8c83271f6eb3740be2c9c4bc734721af53 |
| Snorkel/weak_labels.csv | ec20b72e61bf1c8fd7e605c49583088f70f5802d6cc27f068a7f422a2d0a74fa | a0f724cecec34ad3d9e19184dc8d267e14342da2e7f4f083e5c9cef2afc77068 |

</details>
