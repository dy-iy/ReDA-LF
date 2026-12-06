# v9 → v10 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 14000 | 2000 |
| 投票变化样本 | 720 | 114 |
| LF 覆盖 | 6073 → 6521 | 880 → 942 |
| LF 新增 / 丢失覆盖 | 470 / 22 | 68 / 6 |
| 聚合输出 | 6023 → 6462 | 874 → 934 |
| 新增 / 丢失输出 | 474 / 35 | 69 / 9 |
| 预测变化样本 | 509 | 78 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 58 → 70 | 8 → 9 |
| 概率变化样本 | 509 | 79 |
| 最大概率差的均值 | 0.018107 | 0.019333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 40.50% | 43.20% |
| 全量 Macro-F1 | 50.04% | 52.34% |

验证集：修复 58 · 退化 4 · 新增误标 11


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_not_sexist_no_female_reference | 25 | 5 |
| lf_not_sexist_casual_gender_chat | 5 | 3 |
| lf_not_sexist_attraction_banter | 614 | 90 |
| lf_sexist_promiscuity_shame | 42 | 9 |
| lf_sexist_universal_women_negative | 39 | 7 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 5df053cec305d46872f78d2c19bfddba7e319c6208238bf8ca0bf64ded3a7721 | 4ab6cccfe75b4a914b0d7f85a4105e1872f5edabc49f517e3eb316c83fb1948e |
| results/lf_votes.csv | f916dd614245280edfb1ee8f22163684197a3e47e99cbe0ce63c353ce38f5468 | 12849bca66ed4f7438157536ed902aebf6d26aee6a74c3e97e380bb69a828402 |
| simple_vote/weak_labels.csv | d6429b17381d15c723fc0fc241a74802c17c7914bd9fd74d913c281a89a16a2b | 00caa6eb35a48c83e7c167b7ac8e596e3660f1cb08c47fbd5eaed85da206c6c3 |

</details>
