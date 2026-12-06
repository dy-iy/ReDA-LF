# v3 → v4 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 420 | 46 |
| LF 覆盖 | 2560 → 2713 | 289 → 312 |
| LF 新增 / 丢失覆盖 | 153 / 0 | 23 / 0 |
| 聚合输出 | 2560 → 2713 | 289 → 312 |
| 新增 / 丢失输出 | 153 / 0 | 23 / 0 |
| 预测变化样本 | 163 | 23 |
| 类别翻转 | 10 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 20 → 20 | 1 → 1 |
| 概率变化样本 | 772 | 97 |
| 最大概率差的均值 | 0.007512 | 0.007124 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 51.60% | 56.20% |
| 全量 Macro-F1 | 61.81% | 65.30% |

验证集：修复 23 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_promo_url_spam | 89 | 8 |
| lf_casual_chat_balance_ham | 215 | 23 |
| lf_short_casual_reply_ham | 96 | 13 |
| lf_arrangement_question_ham | 42 | 4 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | d3bb03aef2a47f2f5bcf8d63608395adc1eaf1ecd62f24010fe14a162b2adc37 | 044b50d732e9c446f330bdc315f8304a15eb9404a96bad7fe880f59463297b66 |
| results/lf_votes.csv | 85b82c2cb2a686c8889aae0b605bbccab14f6bd8d2ed41772ec1d72687745467 | e243d1dbb440e8657d496cc96f689f7a7c6fe77da2cb9bffd80fa2b5fc038e2d |
| Snorkel/weak_labels.csv | 22153141bbc2be1e0b4987b2c7eb40a882c922ad92846ec36cc9a7a80cfd2dcf | 49bb8bbb3c9ac4e8b169085cdfbc9ce43c1ec5811d8ef48a5146eed7a63dc315 |

</details>
