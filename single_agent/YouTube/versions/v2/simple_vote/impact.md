# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 1072 | 93 |
| LF 覆盖 | 464 → 1179 | 37 → 103 |
| LF 新增 / 丢失覆盖 | 715 / 0 | 66 / 0 |
| 聚合输出 | 463 → 1177 | 37 → 103 |
| 新增 / 丢失输出 | 716 / 2 | 66 / 0 |
| 预测变化样本 | 718 | 66 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 3 | 0 → 0 |
| 概率变化样本 | 718 | 66 |
| 最大概率差的均值 | 0.212732 | 0.275000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 83.33% |
| 全量 Macro-F1 | 45.91% | 89.09% |

验证集：修复 64 · 退化 0 · 新增误标 2


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_call_to_action_spam | 479 | 31 |
| lf_short_harmless_ham | 398 | 45 |
| lf_general_public_sentiment_ham | 368 | 45 |
| lf_sales_listing_spam | 0 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f148bb39a783c83ce07d35569a7cccadf869ccc088dc2cf048524121404c1c39 | e0862838cc97d324f3d0338dc15b02a7b8cfc33ec2b13558a5e50fe961565720 |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | 6436c5e8e5292c1e07215ed30fd38d98155036ba6e8810fee925a4a9ecdbdb22 |
| simple_vote/weak_labels.csv | be62ffc70dd09a359854369e1eb99dadbdc101b37f941d47faaba53e4af66b2f | a707b4c42558dd24981f2fae70650d076e35460bebece565ea95afcafcad6e5e |

</details>
