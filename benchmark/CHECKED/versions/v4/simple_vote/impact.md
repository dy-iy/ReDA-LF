# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1485 | 212 |
| 投票变化样本 | 541 | 125 |
| LF 覆盖 | 342 → 614 | 91 → 148 |
| LF 新增 / 丢失覆盖 | 299 / 27 | 60 / 3 |
| 聚合输出 | 342 → 610 | 91 → 147 |
| 新增 / 丢失输出 | 297 / 29 | 59 / 3 |
| 预测变化样本 | 326 | 62 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 4 | 0 → 1 |
| 概率变化样本 | 326 | 62 |
| 最大概率差的均值 | 0.109764 | 0.146226 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 41.51% | 69.34% |
| 全量 Macro-F1 | 61.51% | 78.35% |

验证集：修复 59 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_fake_heroic_short | 34 | 4 |
| lf_real_news_lexicon_tail | 487 | 120 |
| lf_fake_social_video_callout | 27 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 6f8cc602636924dd8b5fc3e8d6fead852e1b7c677867c43d357f9037f6520e32 | 93efc2fb0918bfd75e41aeb0bc8b63b01bfad472c507232c3abb82d38ba92d59 |
| results/lf_votes.csv | eb71a68a31eaa668fb070c00bca97cc6afdd18e22a8890c6f005aee52be2ab35 | 2633328f52807b51612e43f518bafce586b6f0c8a242a564f52614995e5457eb |
| simple_vote/weak_labels.csv | 9dddad95bbaac45fb43aaaf6a58cd8fdb9dd5d713f727625b4bbf432a2c9377c | 2c73a05655d7ba8a7f85fb44c85d2f5a67ed316b9d719b699d702ae22de535b0 |

</details>
