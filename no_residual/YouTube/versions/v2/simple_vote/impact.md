# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 625 | 64 |
| LF 覆盖 | 464 → 797 | 37 → 73 |
| LF 新增 / 丢失覆盖 | 333 / 0 | 36 / 0 |
| 聚合输出 | 463 → 764 | 37 → 71 |
| 新增 / 丢失输出 | 314 / 13 | 36 / 2 |
| 预测变化样本 | 331 | 38 |
| 类别翻转 | 4 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 46 | 0 → 2 |
| 概率变化样本 | 340 | 38 |
| 最大概率差的均值 | 0.100336 | 0.158333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.00% | 59.17% |
| 全量 Macro-F1 | 45.91% | 74.41% |

验证集：修复 36 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_short_praise_approval | 254 | 35 |
| lf_engagement_bait_cta | 329 | 22 |
| lf_long_promo_boilerplate | 152 | 13 |
| lf_social_recruit_spam | 53 | 2 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f148bb39a783c83ce07d35569a7cccadf869ccc088dc2cf048524121404c1c39 | d512003070eef1d5e9b474e6085c3fa033d18dd7ef08e7771d6b785b95f7ffe8 |
| results/lf_votes.csv | 03f4a7a18ef660ccd13451ddc7c4f532580c38bf46ef9a76f79095870c320c08 | a322a9edf55d59e480e4c40ba4dc4fb2df4724d7fb72bfce2aa8988714886a0e |
| simple_vote/weak_labels.csv | be62ffc70dd09a359854369e1eb99dadbdc101b37f941d47faaba53e4af66b2f | c3d8da6843ac93ce8367839f09a7738b1a1af6181a7ce4ef2397cbd794f2f6dc |

</details>
