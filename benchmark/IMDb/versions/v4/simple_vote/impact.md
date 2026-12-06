# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 12313 | 1591 |
| LF 覆盖 | 11880 → 15246 | 1479 → 1940 |
| LF 新增 / 丢失覆盖 | 3370 / 4 | 462 / 1 |
| 聚合输出 | 11439 → 14265 | 1406 → 1822 |
| 新增 / 丢失输出 | 3683 / 857 | 513 / 97 |
| 预测变化样本 | 4625 | 622 |
| 类别翻转 | 85 | 12 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 912 → 2095 | 136 → 267 |
| 概率变化样本 | 5319 | 707 |
| 最大概率差的均值 | 0.116965 | 0.124069 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 50.12% | 63.88% |
| 全量 Macro-F1 | 64.12% | 73.74% |

验证集：修复 403 · 退化 59 · 新增误标 122


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_worth_watching | 296 | 41 |
| lf_neg_lex_disappointment | 8273 | 1092 |
| lf_pos_lex_praise | 4040 | 510 |
| lf_neg_adaptation_comparison | 483 | 71 |
| lf_neg_tail_letdown | 132 | 22 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 9d56397913d8d0e41764dcbfecc7c79b1c2eba1ddf0bd06e9951678c80d83354 | b871b4a972efbf07624e817c9f1d98381030243533166581c8f1dcc7032201f5 |
| results/lf_votes.csv | f940e57bdf24964b9b084311c28e2481e0da707241d2daed3c1d01f668ec5987 | 35feb825d8e36f7150309ee5d373f5e8662f2fa31870d94ac404e6ac0179c023 |
| simple_vote/weak_labels.csv | 4c51ec00cfc2e61da0b79f4fdb12b5f2df5f1710182c3a190ad5e956246c2402 | 72c7572aafe60ac47d0793264d96f9c670993f022cac9c9fd61387cb65b4ff57 |

</details>
