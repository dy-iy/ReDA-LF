# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 3006 | 408 |
| LF 覆盖 | 4452 → 6150 | 572 → 828 |
| LF 新增 / 丢失覆盖 | 1698 / 0 | 256 / 0 |
| 聚合输出 | 4370 → 5939 | 559 → 799 |
| 新增 / 丢失输出 | 1683 / 114 | 252 / 12 |
| 预测变化样本 | 1798 | 264 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 117 → 361 | 18 → 44 |
| 概率变化样本 | 1895 | 271 |
| 最大概率差的均值 | 0.045707 | 0.052800 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 19.52% | 26.80% |
| 全量 Macro-F1 | 31.88% | 40.46% |

验证集：修复 188 · 退化 6 · 新增误标 64


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_good_film_phrase | 1165 | 179 |
| lf_negative_bad_film_phrase | 413 | 55 |
| lf_negative_worst_ever | 414 | 45 |
| lf_negative_disappointment_letdown | 440 | 63 |
| lf_positive_recommend_it_worth | 797 | 90 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cf9e076f54082767950ff415c0ce17dbbced832bb6f2ec7139ed82ae4cbda74d | b7d79bdb5bc3461e8012e2753d3aaef5ba6f16c4d5910ef9b1d26bf306681f6e |
| results/lf_votes.csv | a9f4ae47655dd1a81c3545d24415ad183526ff4708511a0a30629b87296b806a | b49cf31d3ea2e57e4b0d63619ed079ee20c46effd04fd90c5cf4cc66aca3c0c7 |
| simple_vote/weak_labels.csv | 29567625e33b4f6e3e23a446480868acecd6ad04ec7fe30983475c92ac2d5619 | 57ca2e1a30086f43e67911df3cc369172b6cb0920cf33ab1b0e9a01897e99fba |

</details>
