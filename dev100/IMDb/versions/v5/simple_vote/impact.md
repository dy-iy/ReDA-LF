# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 100 |
| 投票变化样本 | 2655 | 16 |
| LF 覆盖 | 12490 → 12622 | 73 → 74 |
| LF 新增 / 丢失覆盖 | 331 / 199 | 1 / 0 |
| 聚合输出 | 12071 → 12208 | 72 → 71 |
| 新增 / 丢失输出 | 408 / 271 | 1 / 2 |
| 预测变化样本 | 680 | 3 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 840 → 833 | 6 → 5 |
| 概率变化样本 | 828 | 6 |
| 最大概率差的均值 | 0.017551 | 0.022833 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 69.00% | 69.00% |
| 全量 Macro-F1 | 80.23% | 80.71% |

验证集：修复 1 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_res_pos_worth_endorse | 320 | 4 |
| lf_res_pos_craft_passion_tail | 729 | 5 |
| lf_pos_heartfelt_impact | 1810 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 0ad4a75547f743994b71577892857e8786a5fb1880056a2054ddcc28f05e1275 | 1fc32c662d4182b77dc5462dceb66c37fd2e414937b8a78ed51ee6bf071f9099 |
| results/lf_votes.csv | e6f4bd2ccd68f075e74cc27bee23c573f69fbc41f9983ba3adbd91ebc05f8e53 | 38abe3f59ecba8cb7214fb2178d7ddf446b509a6d6a59e454917066380aa7721 |
| simple_vote/weak_labels.csv | 1861b7b673a60290e89d4b5e0808b66acb496a85d6e8522eab425c1ac287874d | cdb561416b7757e80d4c4ea46748ca4053ced6fdc74c666688d67fbcd2b71769 |

</details>
