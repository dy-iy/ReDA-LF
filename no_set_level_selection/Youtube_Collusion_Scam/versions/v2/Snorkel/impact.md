# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 416 | 140 |
| LF 覆盖 | 309 → 512 | 96 → 162 |
| LF 新增 / 丢失覆盖 | 203 / 0 | 66 / 0 |
| 聚合输出 | 309 → 512 | 96 → 162 |
| 新增 / 丢失输出 | 203 / 0 | 66 / 0 |
| 预测变化样本 | 204 | 67 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 1 | 0 → 1 |
| 概率变化样本 | 381 | 117 |
| 最大概率差的均值 | 0.078180 | 0.098752 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.52% | 51.95% |
| 全量 Macro-F1 | 45.17% | 67.24% |

验证集：修复 66 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_testimonial_lexicon_balance | 298 | 95 |
| lf_antiscam_warning_block | 73 | 20 |
| lf_asset_technical_debate | 32 | 18 |
| lf_struggle_helper_testimony | 62 | 22 |
| lf_title_thumbnail_critique | 4 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 3cf5a9c1909d2f8720dcd5a3bda7bf0794058fe3734d3d736708a980b6d1188f | 23f0dcecd690b957f59200e40af8f38800a92c42a57f807242d7f2f1b0c8b983 |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | 7e6caee139e606fb456f97c2637d47db8ebecbaa9c2cf2e3928257877cb70eef |
| Snorkel/weak_labels.csv | afc7731ff5cebfd707e20b05aab03834a1916ded867c8674d879e43072b4d5bd | 8305a4d5d0482a72440ee054d4f5786c6a1dd38883870a15f4fb22b356988aae |

</details>
