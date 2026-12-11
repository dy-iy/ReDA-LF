# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 18419 | 2244 |
| LF 覆盖 | 55394 → 58385 | 6568 → 6930 |
| LF 新增 / 丢失覆盖 | 3028 / 37 | 376 / 14 |
| 聚合输出 | 55394 → 58385 | 6568 → 6930 |
| 新增 / 丢失输出 | 3028 / 37 | 376 / 14 |
| 预测变化样本 | 3794 | 470 |
| 类别翻转 | 729 | 80 |
| 投票未变但聚合预测变化 | 159 | 5 |
| LF 冲突 | 4244 → 5026 | 433 → 522 |
| 概率变化样本 | 56550 | 6817 |
| 最大概率差的均值 | 0.050234 | 0.049185 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 47.84% | 50.56% |
| 全量 Macro-F1 | 61.65% | 64.01% |

验证集：修复 364 · 退化 38 · 新增误标 92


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
| Snorkel/metrics.json | 090339656bb0d6d61ac392ad8ed3d89608ec828944856e6713e3ee4ba1c37755 | dafe727c1684b9468e181109af417241de8fcae0c7353d7b2dfb5bd090242954 |
| results/lf_votes.csv | 9f69b87ab50bc27433c7bceb5e84689bd2d57c09c17f734fa76d082611cbaf16 | 672782393d8fb995055fa1833dc11dec53664bc8f0a3134c6dfc7c3e2e11292a |
| Snorkel/weak_labels.csv | 3516dd0826cbe13cb9c7d11b586ccfc90347f18406bce16e78b8bd89d1ba6f9a | e89e494d3133d2462a582b4785a723ec6dc260c778d70a82f91cf059774c0b4c |

</details>
