# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 100 |
| 投票变化样本 | 766 | 25 |
| LF 覆盖 | 2655 → 2935 | 67 → 75 |
| LF 新增 / 丢失覆盖 | 280 / 0 | 8 / 0 |
| 聚合输出 | 2655 → 2935 | 67 → 75 |
| 新增 / 丢失输出 | 280 / 0 | 8 / 0 |
| 预测变化样本 | 284 | 8 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 16 → 20 | 0 → 0 |
| 概率变化样本 | 963 | 33 |
| 最大概率差的均值 | 0.006385 | 0.007271 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 67.00% | 75.00% |
| 全量 Macro-F1 | 86.73% | 90.00% |

验证集：修复 8 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_ack_agreement | 229 | 9 |
| lf_ham_moral_quote_net | 156 | 8 |
| lf_ham_html_placeholder | 259 | 6 |
| lf_ham_colloquial_particle | 161 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 56a54417e53fef4a803beb7ce00246aafcc112e45e3fb6cca23189c8815357dd | bd550995a4a5bc415e36cb5bab259016210d4e97ca7bf1f8fe84e6943e1801d9 |
| results/lf_votes.csv | 0d1ab470d15dc2d278695d4a5da1188ecfc69aaedd313212c12ed67eed769f0d | 8958d6029b4351ec19602a5ded29ea28dccf2084427db4ea22b5945022ca99d8 |
| Snorkel/weak_labels.csv | 09d5c63c8493e257b8e1225c1dd9b6b4cba6dbc5f3fffbabc7f3672938a53c2b | b6c7068e225d7502bf8c0b7004471ce7cab3139513e2b43e5b5400b309a15d35 |

</details>
