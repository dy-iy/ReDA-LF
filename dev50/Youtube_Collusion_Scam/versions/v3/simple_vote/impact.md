# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 50 |
| 投票变化样本 | 224 | 18 |
| LF 覆盖 | 658 → 678 | 36 → 39 |
| LF 新增 / 丢失覆盖 | 20 / 0 | 3 / 0 |
| 聚合输出 | 596 → 640 | 34 → 39 |
| 新增 / 丢失输出 | 53 / 9 | 5 / 0 |
| 预测变化样本 | 63 | 5 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 189 → 199 | 8 → 8 |
| 概率变化样本 | 126 | 8 |
| 最大概率差的均值 | 0.020308 | 0.040810 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 68.00% | 78.00% |
| 全量 Macro-F1 | 81.23% | 87.97% |

验证集：修复 5 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_altcoin_compare_debate_no_solicit | 12 | 5 |
| lf_thirdparty_trader_help_praise | 197 | 12 |
| lf_loss_bait_with_trader_referral | 35 | 5 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | f3bd88c3dec57e4f5a6a98abea6db9905f4ade2e7331c12a63e8431b5e9e1637 | 371abd1662f96410e4976a1daef5d1ce4df6c40d05bb187644cc527febc67cc0 |
| results/lf_votes.csv | 570b0418c3dd166d95883184e39b4d252ab8ee0ea16c41be15f037d6ff4fe0cd | aa4fb75f5d30139b0c80352e8f7286db9ffd848f0ed5ef886e2544a1c849e4d7 |
| simple_vote/weak_labels.csv | 5c7a6e4c254b8a289292a75e0c6ce1486cad2edbe58416f7b61c5f187a251262 | 70f4371820bdfff114d0ca908272dde8f8ba14092cd0aef74bf9dfc5dd42a5e3 |

</details>
