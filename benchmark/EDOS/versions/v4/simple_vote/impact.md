# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 812 | 130 |
| LF 覆盖 | 2874 → 3565 | 414 → 519 |
| LF 新增 / 丢失覆盖 | 721 / 30 | 113 / 8 |
| 聚合输出 | 2698 → 3380 | 398 → 502 |
| 新增 / 丢失输出 | 725 / 43 | 113 / 9 |
| 预测变化样本 | 768 | 122 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 179 → 190 | 17 → 18 |
| 概率变化样本 | 769 | 123 |
| 最大概率差的均值 | 0.027429 | 0.030500 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.30% | 20.50% |
| 全量 Macro-F1 | 25.52% | 30.57% |

验证集：修复 106 · 退化 2 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 17 | 4 |
| lf_not_sexist_casual_advice | 21 | 6 |
| lf_not_sexist_profanity_no_female_target | 681 | 102 |
| lf_sexist_absolute_women_negative | 37 | 6 |
| lf_not_sexist_gender_symmetric_discussion | 58 | 12 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 39e2ccf7a6e7fc0d1198155eb52ea08f52747305eae4d7fb0569fa73f62f1211 | 05b1c6301c2ecfa9c087bf962876095d59391b16fcfd99634dad1a552a384a77 |
| results/lf_votes.csv | 76a9e4b10c80b2809073e9a9b3fe9578bdd384447d5b65226ee74c1ba35c1a35 | 3e1b395bbdfb880f7ade592772f93151869c4b29d17288ace99ec8dec9206f85 |
| simple_vote/weak_labels.csv | 81bc0e5645e7529e16cea26932fe6120c4de20a2b1a108898fc191d6f1e94a95 | a2bfede170cd7c4cf8ca24c7800bd2d01a1428d504f72547ca1569b310487ec9 |

</details>
