# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 2053 | 272 |
| LF 覆盖 | 6150 → 7230 | 828 → 947 |
| LF 新增 / 丢失覆盖 | 1136 / 56 | 129 / 10 |
| 聚合输出 | 5939 → 6952 | 799 → 910 |
| 新增 / 丢失输出 | 1173 / 160 | 135 / 24 |
| 预测变化样本 | 1338 | 160 |
| 类别翻转 | 5 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 361 → 479 | 44 → 62 |
| 概率变化样本 | 1392 | 166 |
| 最大概率差的均值 | 0.033501 | 0.031440 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 26.80% | 30.88% |
| 全量 Macro-F1 | 40.46% | 45.13% |

验证集：修复 113 · 退化 11 · 新增误标 23


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_waste | 515 | 73 |
| lf_negative_direct_verdict | 435 | 56 |
| lf_positive_direct_verdict | 420 | 59 |
| lf_positive_personal_enjoyment | 412 | 46 |
| lf_positive_good_film_phrase | 379 | 51 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b7d79bdb5bc3461e8012e2753d3aaef5ba6f16c4d5910ef9b1d26bf306681f6e | e893970728e100785ba7a3d16968f6b6782964cff4355a17c33b92a6acc483b9 |
| results/lf_votes.csv | b49cf31d3ea2e57e4b0d63619ed079ee20c46effd04fd90c5cf4cc66aca3c0c7 | 8dd6e389d472cc1d4c90ff80f422400d0ff11e8be8954e96a806cc77352183b9 |
| simple_vote/weak_labels.csv | 57ca2e1a30086f43e67911df3cc369172b6cb0920cf33ab1b0e9a01897e99fba | 0a1df952162a8fe869306740e7defba8b770da71cc293da930879954a8c52cc1 |

</details>
