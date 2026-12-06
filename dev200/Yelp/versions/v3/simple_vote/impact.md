# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 200 |
| 投票变化样本 | 8659 | 52 |
| LF 覆盖 | 20369 → 20862 | 139 → 143 |
| LF 新增 / 丢失覆盖 | 1798 / 1305 | 10 / 6 |
| 聚合输出 | 19498 → 20153 | 136 → 139 |
| 新增 / 丢失输出 | 2365 / 1710 | 13 / 10 |
| 预测变化样本 | 4531 | 25 |
| 类别翻转 | 456 | 2 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1292 → 1008 | 5 → 5 |
| 概率变化样本 | 4885 | 27 |
| 最大概率差的均值 | 0.083033 | 0.069167 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 59.00% | 63.50% |
| 全量 Macro-F1 | 68.37% | 74.63% |

验证集：修复 15 · 退化 6 · 新增误标 0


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
| simple_vote/metrics.json | eb29a30e368c3a94db03d32e8ab1ddd9d90cffccdcf3cd4719dce5fd329d409f | 7e10d2aafacfd93b495eb1b0a5fa28fad36b45db59822eca50e2c80afa3e5af7 |
| results/lf_votes.csv | 63b36f2e143bd682a408974cef8b2832a26a04e49949c587e02a21f05e1a5f09 | a6a4c78a91814131e9588ea26193ee833fc0e50c7611fd4d5a25df9fbfd08437 |
| simple_vote/weak_labels.csv | 34d14501553fbabddce1f81c7d440b709ff68716cabed08b37b5332a871e03ee | f09b1b478f6cc95c4af1b63724e7375a874572129ed26676656748da396eab59 |

</details>
