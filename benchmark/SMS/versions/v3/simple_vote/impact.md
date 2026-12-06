# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1643 | 179 |
| LF 覆盖 | 1609 → 2560 | 193 → 289 |
| LF 新增 / 丢失覆盖 | 951 / 0 | 96 / 0 |
| 聚合输出 | 1603 → 2553 | 192 → 289 |
| 新增 / 丢失输出 | 953 / 3 | 97 / 0 |
| 预测变化样本 | 958 | 97 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 15 → 20 | 1 → 1 |
| 概率变化样本 | 960 | 97 |
| 最大概率差的均值 | 0.104736 | 0.096333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 38.20% | 57.60% |
| 全量 Macro-F1 | 69.29% | 81.01% |

验证集：修复 97 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_first_person_state_ham | 1107 | 107 |
| lf_personal_net_balance_ham | 1154 | 131 |
| lf_premium_chatline_spam | 19 | 4 |
| lf_placeholder_convo_ham | 75 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 12f1ff70fdc24170543e71b96fae1489836fdd8b3f2b1709f9745ae8149237ed | 0da13d379a42219179e570c36e5342dc30e8ef421220ba3d3d61030495225021 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | 85b82c2cb2a686c8889aae0b605bbccab14f6bd8d2ed41772ec1d72687745467 |
| simple_vote/weak_labels.csv | ba4b0702f3abba65c6302969bdaca06339f0d28fa2f669c848eb5f1a9e557f30 | e9d1eaeb3383c3503c7d08414f02794fc898bcc226233d50b491ffbb43090ae4 |

</details>
