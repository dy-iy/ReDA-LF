# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 1427 | 192 |
| LF 覆盖 | 1692 → 2874 | 259 → 414 |
| LF 新增 / 丢失覆盖 | 1201 / 19 | 161 / 6 |
| 聚合输出 | 1692 → 2874 | 259 → 414 |
| 新增 / 丢失输出 | 1201 / 19 | 161 / 6 |
| 预测变化样本 | 1230 | 167 |
| 类别翻转 | 10 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 7 → 179 | 1 → 17 |
| 概率变化样本 | 2893 | 420 |
| 最大概率差的均值 | 0.009120 | 0.008764 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 10.00% | 15.95% |
| 全量 Macro-F1 | 12.05% | 17.35% |

验证集：修复 119 · 退化 0 · 新增误标 42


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
| Snorkel/metrics.json | 389ea7ef5cd6b31ff53b9b3147353d9a2285b8838442fb9ea4974035f32e3a81 | 0818598b23595db95eb564cb53c79ccf030029bd5f77c862e5c539dea44c31ce |
| results/lf_votes.csv | 773348004ed86dd120309bf07818f9dc902ce022bfad504c2a1b08cef3972d67 | 76a9e4b10c80b2809073e9a9b3fe9578bdd384447d5b65226ee74c1ba35c1a35 |
| Snorkel/weak_labels.csv | 07672d58657b8c737f3937441191a6f1142678b1908da3accc9aa454d7b2ae04 | 09b07506ffcca0e6c22a6ca64add70771fb691ffa9b468b3b4ac6db5435add0e |

</details>
