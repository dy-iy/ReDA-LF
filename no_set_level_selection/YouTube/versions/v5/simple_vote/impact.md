# v3 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 409 | 38 |
| LF 覆盖 | 808 → 899 | 73 → 80 |
| LF 新增 / 丢失覆盖 | 91 / 0 | 7 / 0 |
| 聚合输出 | 803 → 889 | 73 → 80 |
| 新增 / 丢失输出 | 93 / 7 | 7 / 0 |
| 预测变化样本 | 100 | 7 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 9 → 18 | 0 → 0 |
| 概率变化样本 | 103 | 7 |
| 最大概率差的均值 | 0.028924 | 0.029167 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.83% | 66.67% |
| 全量 Macro-F1 | 75.41% | 79.75% |

验证集：修复 7 · 退化 0 · 新增误标 0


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
| simple_vote/metrics.json | 9a97aaae0cee9c4fa35be9201bfcab2ea2c6577511918f50cce37ba808b981c4 | 6fb56053def4543c4027e7b238bacf7bc42a259c646b72017e62adc33d306117 |
| results/lf_votes.csv | ee10d2e4782fd5ac2b2d20341063a7eb2caab771bdf4173bf5d23932fe7493d0 | ff9cbdfc32ba999ab32ed1b663eb090cc434807baf197ee646b52ca223368215 |
| simple_vote/weak_labels.csv | f635fa1721ba1303d42ad3773279235b6ec45154d9fe1a6e998978cfbd791c92 | 6587e1b314f816a6d7095839a49edcab6ac2c0a3a363b069a1238ddd2bee631e |

</details>
