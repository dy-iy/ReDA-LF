# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 200 |
| 投票变化样本 | 9545 | 87 |
| LF 覆盖 | 11535 → 14625 | 126 → 150 |
| LF 新增 / 丢失覆盖 | 3290 / 200 | 25 / 1 |
| 聚合输出 | 11061 → 13709 | 119 → 142 |
| 新增 / 丢失输出 | 3543 / 895 | 29 / 6 |
| 预测变化样本 | 4444 | 35 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 831 → 1762 | 12 → 24 |
| 概率变化样本 | 4911 | 45 |
| 最大概率差的均值 | 0.111879 | 0.090964 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 53.50% | 62.50% |
| 全量 Macro-F1 | 66.98% | 73.01% |

验证集：修复 22 · 退化 4 · 新增误标 7


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_pos_netpolarity_tail | 1626 | 19 |
| lf_pos_mixed_tail_verdict | 8704 | 79 |
| lf_neg_waste_boredom_net | 332 | 3 |
| lf_neg_defect_phrase_net | 121 | 2 |
| lf_pos_craft_praise_net | 808 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 17b43a5497f98ba58f81260871b27deaadd0a4c3b8aec0f4104df870de342886 | e91dfb385a73c88ab8e55230b576dbd736cf9708da1109f238a8a05056990b60 |
| results/lf_votes.csv | d239d099d6f195f085936d56f2155a11c69033eecc4c4295b1725091b45b1439 | 16d3e3c4d0a4647f2d3b1e2bb26057e54e545fc58dae02114c88d951ef0f70f1 |
| simple_vote/weak_labels.csv | 7667663e28eaa2ce247fe959c4c74d73fd99f523a926f829375b9fdc09babff8 | d516c60591925058383cbed0d64f50a883d2fbe24e232da828ffecd8c10a509e |

</details>
