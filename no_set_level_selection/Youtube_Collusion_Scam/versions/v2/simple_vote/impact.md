# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 416 | 140 |
| LF 覆盖 | 309 → 512 | 96 → 162 |
| LF 新增 / 丢失覆盖 | 203 / 0 | 66 / 0 |
| 聚合输出 | 309 → 512 | 96 → 161 |
| 新增 / 丢失输出 | 203 / 0 | 66 / 1 |
| 预测变化样本 | 203 | 67 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 1 | 0 → 1 |
| 概率变化样本 | 204 | 67 |
| 最大概率差的均值 | 0.081077 | 0.108766 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.52% | 51.62% |
| 全量 Macro-F1 | 45.17% | 67.01% |

验证集：修复 65 · 退化 0 · 新增误标 1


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
| simple_vote/metrics.json | 6cfe0e5291a034d6c9b9e01f01c58c92c1967791c1a8b4c319ad84542e6b5e8c | 42fdf6629b14037a4114530f59fae36832a0c2e90612314daf3cdca1151c043f |
| results/lf_votes.csv | 6d772d619f4b1c65ba41ccc436085fd70b60717de3c3f0288958deeaed231664 | 7e6caee139e606fb456f97c2637d47db8ebecbaa9c2cf2e3928257877cb70eef |
| simple_vote/weak_labels.csv | f8f5a5e79a36bb3d6ed62f87cf1f6ba81182554f04c0e5af7d617ac8632d7b6f | eb753bcf27e1279a57b98c8a1ef2a1fec5521451b1f7550b99ac9efda8e9f745 |

</details>
