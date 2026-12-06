# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 200 |
| 投票变化样本 | 19682 | 137 |
| LF 覆盖 | 5373 → 20369 | 34 → 139 |
| LF 新增 / 丢失覆盖 | 15064 / 68 | 105 / 0 |
| 聚合输出 | 5275 → 19498 | 34 → 136 |
| 新增 / 丢失输出 | 14559 / 336 | 103 / 1 |
| 预测变化样本 | 14935 | 104 |
| 类别翻转 | 40 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 110 → 1292 | 0 → 5 |
| 概率变化样本 | 15233 | 106 |
| 最大概率差的均值 | 0.247992 | 0.263333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 16.00% | 59.00% |
| 全量 Macro-F1 | 26.59% | 68.37% |

验证集：修复 87 · 退化 1 · 新增误标 16


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_product | 578 | 2 |
| lf_pos_praise_lexicon | 14761 | 100 |
| lf_neg_wait_value_lexicon | 4329 | 30 |
| lf_neg_service_rude_pattern | 1458 | 14 |
| lf_neg_complaint_lexicon | 2435 | 16 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee13f3db46eaa61870eb7ae9d9b9bcc3ce24ea44bc2699385f826c2ed2e3c817 | eb29a30e368c3a94db03d32e8ab1ddd9d90cffccdcf3cd4719dce5fd329d409f |
| results/lf_votes.csv | ae4ee0d175696dc29fc092fa37c41bbbdb99fabd58a85981850c9ed7b6a38d87 | 63b36f2e143bd682a408974cef8b2832a26a04e49949c587e02a21f05e1a5f09 |
| simple_vote/weak_labels.csv | 17a39514e7b559a8c4af28fb1557761f894c290557806d0cd116b9c4565801f6 | 34d14501553fbabddce1f81c7d440b709ff68716cabed08b37b5332a871e03ee |

</details>
