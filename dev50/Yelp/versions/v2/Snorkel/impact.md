# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 50 |
| 投票变化样本 | 8394 | 15 |
| LF 覆盖 | 5373 → 11429 | 9 → 19 |
| LF 新增 / 丢失覆盖 | 6056 / 0 | 10 / 0 |
| 聚合输出 | 5373 → 11429 | 9 → 19 |
| 新增 / 丢失输出 | 6056 / 0 | 10 / 0 |
| 预测变化样本 | 6238 | 10 |
| 类别翻转 | 182 | 0 |
| 投票未变但聚合预测变化 | 37 | 0 |
| LF 冲突 | 110 → 406 | 0 → 2 |
| 概率变化样本 | 11429 | 19 |
| 最大概率差的均值 | 0.109871 | 0.112297 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 16.00% | 36.00% |
| 全量 Macro-F1 | 26.16% | 51.60% |

验证集：修复 10 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_neg_never_return_phrase | 2362 | 3 |
| lf_pos_exclaim_enthusiasm | 5014 | 10 |
| lf_lb_neg_long_review | 1786 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 5c525a66af0ca8d2808ecf3e1456a3049f77f28fd92b2b04a68d2d818b7f9567 | a5c097d73935f2dd0ee5121e6b0006c63f09d24c4d475967cc4f1ddcc20c2351 |
| results/lf_votes.csv | 846307a217036cb461924cfc6e41d7116f924fbf92c9e999959578e46c1dcc8b | 2d67e932becbd1aa651d10b2cf33e24bf3d3f63075f67dfa0a00384d5a7d3d38 |
| Snorkel/weak_labels.csv | bbaebe7c2fbe17913e0edaceef0ff8dd8ddcd985ed67496e05f57ae1ef964e70 | 8d411db95dd245e97fdc4964504df4f81bc27cb1e9a6d6a23aff7dca9b99131b |

</details>
