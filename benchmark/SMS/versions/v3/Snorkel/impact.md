# v2 → v3 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1643 | 179 |
| LF 覆盖 | 1609 → 2560 | 193 → 289 |
| LF 新增 / 丢失覆盖 | 951 / 0 | 96 / 0 |
| 聚合输出 | 1609 → 2560 | 193 → 289 |
| 新增 / 丢失输出 | 951 / 0 | 96 / 0 |
| 预测变化样本 | 968 | 98 |
| 类别翻转 | 17 | 2 |
| 投票未变但聚合预测变化 | 4 | 0 |
| LF 冲突 | 15 → 20 | 1 → 1 |
| 概率变化样本 | 2330 | 264 |
| 最大概率差的均值 | 0.034341 | 0.034103 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 32.00% | 51.60% |
| 全量 Macro-F1 | 48.78% | 61.81% |

验证集：修复 98 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_first_person_state_ham | 1107 | 107 |
| lf_personal_net_balance_ham | 1154 | 131 |
| lf_premium_chatline_spam | 19 | 4 |
| lf_placeholder_convo_ham | 75 | 9 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 9258a3c91568ec88064278ff620747a5a73a3c8f27b862cb8690aee564b24a08 | d3bb03aef2a47f2f5bcf8d63608395adc1eaf1ecd62f24010fe14a162b2adc37 |
| results/lf_votes.csv | 5c483e97f8783d5ca4942e3e2d8dc08911034d1412a4032f827babcae5617b37 | 85b82c2cb2a686c8889aae0b605bbccab14f6bd8d2ed41772ec1d72687745467 |
| Snorkel/weak_labels.csv | da89474057ed5b78ebd5423e4d726b89e242de085ef75a864e5362c5eb58e9c0 | 22153141bbc2be1e0b4987b2c7eb40a882c922ad92846ec36cc9a7a80cfd2dcf |

</details>
