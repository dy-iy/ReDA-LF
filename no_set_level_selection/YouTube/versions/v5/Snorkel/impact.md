# v3 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 409 | 38 |
| LF 覆盖 | 808 → 899 | 73 → 80 |
| LF 新增 / 丢失覆盖 | 91 / 0 | 7 / 0 |
| 聚合输出 | 808 → 899 | 73 → 80 |
| 新增 / 丢失输出 | 91 / 0 | 7 / 0 |
| 预测变化样本 | 110 | 11 |
| 类别翻转 | 19 | 4 |
| 投票未变但聚合预测变化 | 12 | 4 |
| LF 冲突 | 9 → 18 | 0 → 0 |
| 概率变化样本 | 736 | 62 |
| 最大概率差的均值 | 0.053575 | 0.054431 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.00% | 64.17% |
| 全量 Macro-F1 | 74.42% | 76.86% |

验证集：修复 8 · 退化 3 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_music_topic_balance | 175 | 23 |
| lf_spam_sub_exchange | 78 | 5 |
| lf_spam_check_my_channel | 167 | 10 |
| lf_ham_memory_nostalgia | 8 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 6a4666879f3a3a9a53957df111ab96bc61c7bb9a0047edfbf60f87327ace29c1 | d00e48ecc04f37dc6e665d63899644dbe7559ec2acde60c905a7ffba998803b0 |
| results/lf_votes.csv | ee10d2e4782fd5ac2b2d20341063a7eb2caab771bdf4173bf5d23932fe7493d0 | ff9cbdfc32ba999ab32ed1b663eb090cc434807baf197ee646b52ca223368215 |
| Snorkel/weak_labels.csv | 574efbbe8739ec7deb8e4eac5ecfdd0fb243cc0da5e83e20aa45d6f973bddea4 | 5229a5419907b27cbb71a0fea5f277423de1c8038ff6d4b0c172bbee419ff84a |

</details>
