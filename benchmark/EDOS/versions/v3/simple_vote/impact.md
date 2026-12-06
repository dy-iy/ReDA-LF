# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1427 | 192 |
| LF 覆盖 | 1692 → 2874 | 259 → 414 |
| LF 新增 / 丢失覆盖 | 1201 / 19 | 161 / 6 |
| 聚合输出 | 1685 → 2698 | 258 → 398 |
| 新增 / 丢失输出 | 1195 / 182 | 161 / 21 |
| 预测变化样本 | 1378 | 182 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 179 | 1 → 17 |
| 概率变化样本 | 1381 | 183 |
| 最大概率差的均值 | 0.049321 | 0.045667 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 12.05% | 15.30% |
| 全量 Macro-F1 | 20.05% | 25.52% |

验证集：修复 80 · 退化 15 · 新增误标 81


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_url_gender_no_insult | 20 | 3 |
| lf_not_sexist_citation_context | 4 | 4 |
| lf_not_sexist_casual_advice | 455 | 58 |
| lf_sexist_women_generalization | 27 | 5 |
| lf_sexist_violent_target_female | 932 | 123 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ca58d298c5f5f8576c8e0b3402652ccfa89bcbb73caf0e6925300542c1318bd6 | 39e2ccf7a6e7fc0d1198155eb52ea08f52747305eae4d7fb0569fa73f62f1211 |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 76a9e4b10c80b2809073e9a9b3fe9578bdd384447d5b65226ee74c1ba35c1a35 |
| simple_vote/weak_labels.csv | f7044973f42c608fdca017569a44681c6aa4c11c7f412512fce67b89c29a7fda | 81bc0e5645e7529e16cea26932fe6120c4de20a2b1a108898fc191d6f1e94a95 |

</details>
