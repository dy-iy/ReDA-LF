# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 100 |
| 投票变化样本 | 766 | 25 |
| LF 覆盖 | 2655 → 2935 | 67 → 75 |
| LF 新增 / 丢失覆盖 | 280 / 0 | 8 / 0 |
| 聚合输出 | 2644 → 2920 | 67 → 75 |
| 新增 / 丢失输出 | 280 / 4 | 8 / 0 |
| 预测变化样本 | 284 | 8 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 16 → 20 | 0 → 0 |
| 概率变化样本 | 284 | 8 |
| 最大概率差的均值 | 0.031065 | 0.040000 |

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
| simple_vote/metrics.json | 741a9f67bb91192eeca4f8c625cbb49a736c280482ca98bd0fbf3f1a46976afb | c2db070dfd1893777a441b0f0a8ee234fa3e03e2f71048e60f898385c68e6f90 |
| results/lf_votes.csv | 0d1ab470d15dc2d278695d4a5da1188ecfc69aaedd313212c12ed67eed769f0d | 8958d6029b4351ec19602a5ded29ea28dccf2084427db4ea22b5945022ca99d8 |
| simple_vote/weak_labels.csv | bed2acd73b964e20c4ab656dbb473e16fb70c4632f69065c5ade53daf581413a | cead6c3bc76122abd03e23fc012d1b19005291a0e4deb2e0d6f67495c5aed5e8 |

</details>
