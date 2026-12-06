# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 33165 | 4280 |
| LF 覆盖 | 69015 → 76660 | 8305 → 9401 |
| LF 新增 / 丢失覆盖 | 12071 / 4426 | 1695 / 599 |
| 聚合输出 | 69015 → 76660 | 8305 → 9401 |
| 新增 / 丢失输出 | 12071 / 4426 | 1695 / 599 |
| 预测变化样本 | 22761 | 3049 |
| 类别翻转 | 6264 | 755 |
| 投票未变但聚合预测变化 | 43 | 6 |
| LF 冲突 | 6673 → 11512 | 769 → 1380 |
| 概率变化样本 | 70195 | 8769 |
| 最大概率差的均值 | 0.164704 | 0.168293 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 56.97% | 63.82% |
| 全量 Macro-F1 | 67.26% | 71.37% |

验证集：修复 1569 · 退化 747 · 新增误标 804


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 9826 | 1468 |
| lf_sports_results | 7529 | 931 |
| lf_business_earnings | 7741 | 934 |
| lf_business_economy | 6234 | 631 |
| lf_technology_science | 9229 | 1219 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | f8cb9746cd88411ef5915856e60bdc9ff0ac437350f897c3c8c46fb267f5fc85 | 7b9ea44dcd742a2897526517e67436c60d3d583a6a4773fda46f484b094085dc |
| results/lf_votes.csv | bfea6b8170b83ac3f5e96bcc4d89ac51de8d9f9bbb1dfb3a2b0eed6062aeb3b9 | e0100d641f6b05ecafb6c8b9e16d1c4beceaa2082a076442c0bbf36da3063008 |
| Snorkel/weak_labels.csv | 5140d01ad543cae6d8cb4dd7e1c5803b1dd725c1cff2083732935c7997927d71 | fe4c0e8335258f9abf8c1581109dd59d33ce1cd06a944d1a3fa0c5dba3e159c6 |

</details>
