# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 673 | 62 |
| LF 覆盖 | 464 → 864 | 37 → 73 |
| LF 新增 / 丢失覆盖 | 400 / 0 | 36 / 0 |
| 聚合输出 | 463 → 863 | 37 → 72 |
| 新增 / 丢失输出 | 400 / 0 | 36 / 1 |
| 预测变化样本 | 400 | 37 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 1 | 0 → 1 |
| 概率变化样本 | 400 | 37 |
| 最大概率差的均值 | 0.118624 | 0.154167 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 58.33% |
| 全量 Macro-F1 | 45.91% | 72.62% |

验证集：修复 35 · 退化 1 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_positive_praise_ham | 294 | 38 |
| lf_checkout_share_promo | 266 | 15 |
| lf_reciprocal_engagement_spam | 114 | 7 |
| lf_emotional_impact_ham | 4 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f148bb39a783c83ce07d35569a7cccadf869ccc088dc2cf048524121404c1c39 | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a |
| simple_vote/weak_labels.csv | be62ffc70dd09a359854369e1eb99dadbdc101b37f941d47faaba53e4af66b2f | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c |

</details>
