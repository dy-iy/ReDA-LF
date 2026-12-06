# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 1757 | 234 |
| LF 覆盖 | 15246 → 15338 | 1940 → 1943 |
| LF 新增 / 丢失覆盖 | 95 / 3 | 3 / 0 |
| 聚合输出 | 14265 → 14321 | 1822 → 1828 |
| 新增 / 丢失输出 | 151 / 95 | 15 / 9 |
| 预测变化样本 | 247 | 25 |
| 类别翻转 | 1 | 1 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2095 → 2259 | 267 → 286 |
| 概率变化样本 | 481 | 59 |
| 最大概率差的均值 | 0.006652 | 0.005358 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.88% | 64.24% |
| 全量 Macro-F1 | 73.74% | 74.07% |

验证集：修复 13 · 退化 4 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_contrast_conclusion | 934 | 139 |
| lf_neg_craft_criticism | 371 | 48 |
| lf_pos_rewatch_enduring | 214 | 26 |
| lf_pos_understatement | 430 | 46 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | b871b4a972efbf07624e817c9f1d98381030243533166581c8f1dcc7032201f5 | 61622406685df03e9e709bc19ec61b0aa1d8ca6c63a8fdac03cf743af3137fc0 |
| results/lf_votes.csv | 35feb825d8e36f7150309ee5d373f5e8662f2fa31870d94ac404e6ac0179c023 | f93d3dba2435e09da4b11228211753904fd1b84a6432e314db1454d6d55e2d6c |
| simple_vote/weak_labels.csv | 72c7572aafe60ac47d0793264d96f9c670993f022cac9c9fd61387cb65b4ff57 | 0cff479a30d3260d2c36e8054b9cf697f7f27eb09379275ec9c24cef499d02cc |

</details>
