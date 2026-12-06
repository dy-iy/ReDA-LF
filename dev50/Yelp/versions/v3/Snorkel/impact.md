# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 50 |
| 投票变化样本 | 4385 | 7 |
| LF 覆盖 | 11429 → 12582 | 19 → 21 |
| LF 新增 / 丢失覆盖 | 1153 / 0 | 2 / 0 |
| 聚合输出 | 11429 → 12582 | 19 → 21 |
| 新增 / 丢失输出 | 1153 / 0 | 2 / 0 |
| 预测变化样本 | 1280 | 2 |
| 类别翻转 | 127 | 0 |
| 投票未变但聚合预测变化 | 4 | 0 |
| LF 冲突 | 406 → 495 | 2 → 2 |
| 概率变化样本 | 11156 | 20 |
| 最大概率差的均值 | 0.034838 | 0.032213 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.00% | 40.00% |
| 全量 Macro-F1 | 51.60% | 55.82% |

验证集：修复 2 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_lb_neg_tail_verdict | 1730 | 2 |
| lf_pos_gem_favorite | 2682 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | a5c097d73935f2dd0ee5121e6b0006c63f09d24c4d475967cc4f1ddcc20c2351 | 1692c1f5149375e02249c152325c79b357b8843fa30a6bfb6c44062cee5fef63 |
| results/lf_votes.csv | 2d67e932becbd1aa651d10b2cf33e24bf3d3f63075f67dfa0a00384d5a7d3d38 | 0fecc1a493b4333cd0d5fdd5d42fcfddefacc58f94d5f311c7b714671b8e7f00 |
| Snorkel/weak_labels.csv | 8d411db95dd245e97fdc4964504df4f81bc27cb1e9a6d6a23aff7dca9b99131b | 9c3cecc2ecff56dbdb4eecc4d493cd7e3dcaef0c03983ca35d252cea3f94bcc2 |

</details>
