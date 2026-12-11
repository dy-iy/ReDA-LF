# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 18419 | 2244 |
| LF 覆盖 | 55394 → 58385 | 6568 → 6930 |
| LF 新增 / 丢失覆盖 | 3028 / 37 | 376 / 14 |
| 聚合输出 | 52639 → 55767 | 6289 → 6679 |
| 新增 / 丢失输出 | 3775 / 647 | 481 / 91 |
| 预测变化样本 | 4431 | 572 |
| 类别翻转 | 9 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4244 → 5026 | 433 → 522 |
| 概率变化样本 | 5508 | 705 |
| 最大概率差的均值 | 0.029527 | 0.030381 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 46.32% | 49.41% |
| 全量 Macro-F1 | 60.56% | 63.36% |

验证集：修复 412 · 退化 41 · 新增误标 69


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_match_report | 80 | 31 |
| lf_business_ceo_corporate | 1856 | 244 |
| lf_scitech_web_software | 3471 | 386 |
| lf_business_finance_market | 9193 | 944 |
| lf_sports_team_report_generic | 4458 | 704 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 4294b3076f83df920c4167df553508d58376926d56dd7e715609e10a3960d0ea | 3f54ebb879550e7e1ce75310669ad3da933a60e9ee1a351d15950c1030efe80a |
| results/lf_votes.csv | 9f69b87ab50bc27433c7bceb5e84689bd2d57c09c17f734fa76d082611cbaf16 | 672782393d8fb995055fa1833dc11dec53664bc8f0a3134c6dfc7c3e2e11292a |
| simple_vote/weak_labels.csv | 87ea8948ff6bdabc4821dbe296e761569a9becf65e61af6b9746bada50bee045 | 7cce8207bab958fbdebb91bb43222e244b620ed1a14e56aee421e0789a9fddc9 |

</details>
