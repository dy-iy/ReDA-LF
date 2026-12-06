# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 50 |
| 投票变化样本 | 595 | 31 |
| LF 覆盖 | 309 → 658 | 18 → 36 |
| LF 新增 / 丢失覆盖 | 349 / 0 | 18 / 0 |
| 聚合输出 | 309 → 596 | 18 → 34 |
| 新增 / 丢失输出 | 303 / 16 | 16 / 0 |
| 预测变化样本 | 320 | 16 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 189 | 0 → 8 |
| 概率变化样本 | 434 | 22 |
| 最大概率差的均值 | 0.149841 | 0.190000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 36.00% | 68.00% |
| 全量 Macro-F1 | 51.39% | 81.23% |

验证集：修复 16 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_testimonial_net_lexicon | 429 | 24 |
| lf_price_target_debate_no_pitch | 326 | 15 |
| lf_private_channel_hook_cluster | 53 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | cf608899d5228ea454bd49341659300278b41b8031d649ea0935bfb6721f6c4a | f3bd88c3dec57e4f5a6a98abea6db9905f4ade2e7331c12a63e8431b5e9e1637 |
| results/lf_votes.csv | 12c1890ea7d4f3c09d735a54ffef6a5c395239b53e3b7b9ab3b45702eb7f707e | 570b0418c3dd166d95883184e39b4d252ab8ee0ea16c41be15f037d6ff4fe0cd |
| simple_vote/weak_labels.csv | 81e8f76a2cb67abc8856a68dad5b8b6244aa5b71e760d94d13d3da316a1ebd31 | 5c7a6e4c254b8a289292a75e0c6ce1486cad2edbe58416f7b61c5f187a251262 |

</details>
