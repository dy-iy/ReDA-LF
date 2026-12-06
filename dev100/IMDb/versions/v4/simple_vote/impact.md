# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 100 |
| 投票变化样本 | 6133 | 33 |
| LF 覆盖 | 11362 → 12490 | 65 → 73 |
| LF 新增 / 丢失覆盖 | 1216 / 88 | 8 / 0 |
| 聚合输出 | 11026 → 12071 | 65 → 72 |
| 新增 / 丢失输出 | 1357 / 312 | 8 / 1 |
| 预测变化样本 | 1700 | 9 |
| 类别翻转 | 31 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 580 → 840 | 4 → 6 |
| 概率变化样本 | 1895 | 12 |
| 最大概率差的均值 | 0.042627 | 0.048000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 61.00% | 69.00% |
| 全量 Macro-F1 | 73.90% | 80.23% |

验证集：修复 8 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_res_pos_net_lexicon | 244 | 3 |
| lf_res_neg_letdown_tail | 2439 | 13 |
| lf_res_pos_craft_passion_tail | 3277 | 15 |
| lf_res_neg_pretension_substance | 181 | 1 |
| lf_res_neg_adaption_letdown | 312 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | dc5eac0b75df1a01722f9f0c1dcb1de9c93d5e6a6668d1a1cb8f74928e28698b | 0ad4a75547f743994b71577892857e8786a5fb1880056a2054ddcc28f05e1275 |
| results/lf_votes.csv | fd0e1b608fcf1c83277b9b572d07536deea7de41149cd0a171875fc86d75ebdf | e6f4bd2ccd68f075e74cc27bee23c573f69fbc41f9983ba3adbd91ebc05f8e53 |
| simple_vote/weak_labels.csv | 49717d629c4dc3fc22cad803e476214e35fec914fa05f327d77cb3602924b844 | 1861b7b673a60290e89d4b5e0808b66acb496a85d6e8522eab425c1ac287874d |

</details>
