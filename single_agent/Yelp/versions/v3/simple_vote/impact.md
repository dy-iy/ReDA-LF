# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 30400 | 3800 |
| 投票变化样本 | 15457 | 1969 |
| LF 覆盖 | 14802 → 21446 | 1961 → 2745 |
| LF 新增 / 丢失覆盖 | 6644 / 0 | 784 / 0 |
| 聚合输出 | 14276 → 20313 | 1906 → 2604 |
| 新增 / 丢失输出 | 6769 / 732 | 797 / 99 |
| 预测变化样本 | 7645 | 915 |
| 类别翻转 | 144 | 19 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 683 → 2152 | 71 → 284 |
| 概率变化样本 | 8160 | 995 |
| 最大概率差的均值 | 0.127512 | 0.123683 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 44.95% | 61.53% |
| 全量 Macro-F1 | 59.51% | 73.02% |

验证集：修复 691 · 退化 61 · 新增误标 125


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_positive_general | 5338 | 756 |
| lf_negative_general | 8101 | 965 |
| lf_negative_service_general | 3009 | 364 |
| lf_negative_value | 2721 | 334 |
| lf_negative_return_general | 2665 | 338 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e7d36152d41f5b2dcc6c9581a6bf196497c69c6967bb10f9ef30d19287b8312b | c4f50c3f337274c08f9a216c936512b1781137f265bc36254e98294533ea0e00 |
| results/lf_votes.csv | d2e6ca525ce70bfb81a78db8684d77921371d90b22dd77f2f936ca08402854c5 | b595dbdf3539d34cd3a0c833fd1a4036e7b5d19abf2e7be81bc3b0c2b16f091b |
| simple_vote/weak_labels.csv | fe82efd8088459b6a97465764d76e74d2dba7d3e76c356e0633b6cf41841f425 | b8d9c056a2b6dac3f3dcf6102cf98d90f53a8d9e8108123606611615b58a5560 |

</details>
