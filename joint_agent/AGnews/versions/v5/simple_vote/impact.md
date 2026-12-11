# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 9308 | 1120 |
| LF 覆盖 | 58385 → 60136 | 6930 → 7186 |
| LF 新增 / 丢失覆盖 | 1751 / 0 | 256 / 0 |
| 聚合输出 | 55767 → 57397 | 6679 → 6911 |
| 新增 / 丢失输出 | 2028 / 398 | 275 / 43 |
| 预测变化样本 | 2426 | 318 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 5026 → 5484 | 522 → 579 |
| 概率变化样本 | 2973 | 392 |
| 最大概率差的均值 | 0.016705 | 0.018580 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 49.41% | 51.01% |
| 全量 Macro-F1 | 63.36% | 64.70% |

验证集：修复 214 · 退化 22 · 新增误标 61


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
| simple_vote/metrics.json | 3f54ebb879550e7e1ce75310669ad3da933a60e9ee1a351d15950c1030efe80a | 71e33d6a31585a98fb0077b897f8e51789742e8f31cf9d97945b39f9f6ed74d3 |
| results/lf_votes.csv | 672782393d8fb995055fa1833dc11dec53664bc8f0a3134c6dfc7c3e2e11292a | bc98275c76a9c7486bffd11bef7e129d11660ce46d3d8260c202e8071b63a62a |
| simple_vote/weak_labels.csv | 7cce8207bab958fbdebb91bb43222e244b620ed1a14e56aee421e0789a9fddc9 | ff95b2400c4eea5734dfa5cc0bd91a26d64f6356988c08e5c26ef1cb9963ac20 |

</details>
