# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 1148 | 159 |
| LF 覆盖 | 7230 → 7665 | 947 → 995 |
| LF 新增 / 丢失覆盖 | 435 / 0 | 48 / 0 |
| 聚合输出 | 6952 → 7380 | 910 → 955 |
| 新增 / 丢失输出 | 479 / 51 | 57 / 12 |
| 预测变化样本 | 531 | 69 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 479 → 542 | 62 → 75 |
| 概率变化样本 | 577 | 74 |
| 最大概率差的均值 | 0.012799 | 0.012713 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 30.88% | 32.88% |
| 全量 Macro-F1 | 45.13% | 47.55% |

验证集：修复 54 · 退化 4 · 新增误标 3


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_low_rating_verdict | 37 | 3 |
| lf_positive_high_rating_verdict | 6 | 0 |
| lf_negative_boredom_verdict | 259 | 33 |
| lf_negative_skip_or_save | 794 | 116 |
| lf_positive_entertaining_verdict | 81 | 8 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e893970728e100785ba7a3d16968f6b6782964cff4355a17c33b92a6acc483b9 | f870ca63a705d04c9670390aab3a2396f61b99efffdb6dab4f16fac629615400 |
| results/lf_votes.csv | 8dd6e389d472cc1d4c90ff80f422400d0ff11e8be8954e96a806cc77352183b9 | 34fc07a659c4f1b4df737fc97e941c8c83271f6eb3740be2c9c4bc734721af53 |
| simple_vote/weak_labels.csv | 0a1df952162a8fe869306740e7defba8b770da71cc293da930879954a8c52cc1 | 8163d6325993a86f3aaddcf0cd53f0052909a253d66fb15ff52a27bd9f1d4a5a |

</details>
