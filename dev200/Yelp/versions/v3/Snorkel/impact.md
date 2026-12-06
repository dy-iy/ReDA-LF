# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 200 |
| 投票变化样本 | 8659 | 52 |
| LF 覆盖 | 20369 → 20862 | 139 → 143 |
| LF 新增 / 丢失覆盖 | 1798 / 1305 | 10 / 6 |
| 聚合输出 | 20369 → 20862 | 139 → 143 |
| 新增 / 丢失输出 | 1798 / 1305 | 10 / 6 |
| 预测变化样本 | 3949 | 22 |
| 类别翻转 | 846 | 6 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1292 → 1008 | 5 → 5 |
| 概率变化样本 | 19347 | 131 |
| 最大概率差的均值 | 0.075428 | 0.068927 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.50% | 64.50% |
| 全量 Macro-F1 | 69.88% | 74.99% |

验证集：修复 14 · 退化 6 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_service | 325 | 2 |
| lf_pos_praise_lexicon | 2451 | 14 |
| lf_neg_disappointment_lexicon | 4994 | 34 |
| lf_neg_return_cancel_pattern | 1703 | 11 |
| lf_neg_concession_tail_lexicon | 2766 | 20 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | ef8236ddfb2c6917489f32efee129f63efc5a819fa1ed06ffadeabaa970a6b5f | 6d945553954d817c418f61d1195f1a032c7e98258829c084f0d1ad0400aa116b |
| results/lf_votes.csv | 63b36f2e143bd682a408974cef8b2832a26a04e49949c587e02a21f05e1a5f09 | a6a4c78a91814131e9588ea26193ee833fc0e50c7611fd4d5a25df9fbfd08437 |
| Snorkel/weak_labels.csv | 0dc7fd514cae55dfd5a7838f87a6d51f7fd38416f151c5c65f72db2cb1d6160e | c07413112fd840726169f81ffd66794f53b87a3d76742fb349ddb5c728d2ef91 |

</details>
