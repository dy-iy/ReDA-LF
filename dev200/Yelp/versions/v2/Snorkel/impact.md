# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 200 |
| 投票变化样本 | 19682 | 137 |
| LF 覆盖 | 5373 → 20369 | 34 → 139 |
| LF 新增 / 丢失覆盖 | 15064 / 68 | 105 / 0 |
| 聚合输出 | 5373 → 20369 | 34 → 139 |
| 新增 / 丢失输出 | 15064 / 68 | 105 / 0 |
| 预测变化样本 | 15402 | 105 |
| 类别翻转 | 270 | 0 |
| 投票未变但聚合预测变化 | 10 | 0 |
| LF 冲突 | 110 → 1292 | 0 → 5 |
| 概率变化样本 | 20437 | 139 |
| 最大概率差的均值 | 0.194520 | 0.203574 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 16.00% | 60.50% |
| 全量 Macro-F1 | 26.59% | 69.88% |

验证集：修复 89 · 退化 0 · 新增误标 16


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
| Snorkel/metrics.json | 629a081ed99ae292cd2b33f439c20b622079fe8b2aff25b13fc71cf48105ef4d | ef8236ddfb2c6917489f32efee129f63efc5a819fa1ed06ffadeabaa970a6b5f |
| results/lf_votes.csv | ae4ee0d175696dc29fc092fa37c41bbbdb99fabd58a85981850c9ed7b6a38d87 | 63b36f2e143bd682a408974cef8b2832a26a04e49949c587e02a21f05e1a5f09 |
| Snorkel/weak_labels.csv | af4bbc6a28de6b5b3fe5f1528eaf336cd7af9015b0ff7f15d38a8da842272129 | 0dc7fd514cae55dfd5a7838f87a6d51f7fd38416f151c5c65f72db2cb1d6160e |

</details>
