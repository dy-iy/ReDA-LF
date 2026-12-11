# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 42 | 5 |
| LF 覆盖 | 1051 → 1057 | 95 → 98 |
| LF 新增 / 丢失覆盖 | 6 / 0 | 3 / 0 |
| 聚合输出 | 1048 → 1038 | 95 → 98 |
| 新增 / 丢失输出 | 6 / 16 | 3 / 0 |
| 预测变化样本 | 22 | 3 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 4 → 25 | 0 → 1 |
| 概率变化样本 | 27 | 4 |
| 最大概率差的均值 | 0.007463 | 0.015278 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 76.67% | 79.17% |
| 全量 Macro-F1 | 85.22% | 86.90% |

验证集：修复 3 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_comment_upvote_bait | 27 | 3 |
| lf_nostalgia_year_viewing | 9 | 1 |
| lf_search_checkout_cover | 6 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 2b43b3de2f31b7ad1d371848fbca86cb53c3eac32f3c7660a95c8fdd80e33936 | e01f920feb999575177de8fe3edcad5341c44a8696d04f355f3d25d26981ab74 |
| results/lf_votes.csv | 684190e7536f637b3b3ccfa9271df7b1d1dc83f5b21be48a55ab2700b9e34253 | 9c814d42212717bb72436935fc4fb63899aacda307042d7c43ec581a120087bc |
| simple_vote/weak_labels.csv | 9c6b87b85339b52accdb95f03150b86684fe2e4f64dc2a12fe505f762128c360 | 6a1906df94d16816f5a91feecfb40cc3df0f4ed28eeec4358ee5ba9091f7340a |

</details>
