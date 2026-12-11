# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 9308 | 1120 |
| LF 覆盖 | 58385 → 60136 | 6930 → 7186 |
| LF 新增 / 丢失覆盖 | 1751 / 0 | 256 / 0 |
| 聚合输出 | 58385 → 60136 | 6930 → 7186 |
| 新增 / 丢失输出 | 1751 / 0 | 256 / 0 |
| 预测变化样本 | 2044 | 283 |
| 类别翻转 | 293 | 27 |
| 投票未变但聚合预测变化 | 21 | 0 |
| LF 冲突 | 5026 → 5484 | 522 → 579 |
| 概率变化样本 | 44472 | 5322 |
| 最大概率差的均值 | 0.024085 | 0.022363 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 50.56% | 52.22% |
| 全量 Macro-F1 | 64.01% | 65.30% |

验证集：修复 213 · 退化 14 · 新增误标 68


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_business_trade_sanctions | 693 | 112 |
| lf_scitech_media_format_standards | 700 | 90 |
| lf_scitech_space_research | 2656 | 282 |
| lf_scitech_online_media_search | 1877 | 196 |
| lf_sports_result_verbs | 3473 | 451 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | dafe727c1684b9468e181109af417241de8fcae0c7353d7b2dfb5bd090242954 | 5296d4cb324353c0827273aa728756bcbcc414a99f6f799a21a8ce1c7e68f070 |
| results/lf_votes.csv | 672782393d8fb995055fa1833dc11dec53664bc8f0a3134c6dfc7c3e2e11292a | bc98275c76a9c7486bffd11bef7e129d11660ce46d3d8260c202e8071b63a62a |
| Snorkel/weak_labels.csv | e89e494d3133d2462a582b4785a723ec6dc260c778d70a82f91cf059774c0b4c | 6610a0b8fdd27ae0360da79139b65a18ad6d69f7bb044860c00f39b1e83cf785 |

</details>
