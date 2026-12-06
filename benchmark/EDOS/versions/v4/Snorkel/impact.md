# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 812 | 130 |
| LF 覆盖 | 2874 → 3565 | 414 → 519 |
| LF 新增 / 丢失覆盖 | 721 / 30 | 113 / 8 |
| 聚合输出 | 2874 → 3565 | 414 → 519 |
| 新增 / 丢失输出 | 721 / 30 | 113 / 8 |
| 预测变化样本 | 767 | 124 |
| 类别翻转 | 16 | 3 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 179 → 190 | 17 → 18 |
| 概率变化样本 | 3595 | 527 |
| 最大概率差的均值 | 0.011417 | 0.012227 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 15.95% | 21.20% |
| 全量 Macro-F1 | 17.35% | 21.84% |

验证集：修复 107 · 退化 2 · 新增误标 9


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
| Snorkel/metrics.json | 0818598b23595db95eb564cb53c79ccf030029bd5f77c862e5c539dea44c31ce | 4437c3006b3f3ad77eb9ff12a8ceff00c930df5d0d44084b090703260b8ac63f |
| results/lf_votes.csv | 76a9e4b10c80b2809073e9a9b3fe9578bdd384447d5b65226ee74c1ba35c1a35 | 3e1b395bbdfb880f7ade592772f93151869c4b29d17288ace99ec8dec9206f85 |
| Snorkel/weak_labels.csv | 09b07506ffcca0e6c22a6ca64add70771fb691ffa9b468b3b4ac6db5435add0e | 9ce4a6c8e40764dad74a221bb49422bfd9f282abd1df386d65c7b2005e08bfc4 |

</details>
