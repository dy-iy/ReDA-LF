# v1 → v2 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1485 | 212 |
| 投票变化样本 | 266 | 72 |
| LF 覆盖 | 157 → 331 | 31 → 85 |
| LF 新增 / 丢失覆盖 | 174 / 0 | 54 / 0 |
| 聚合输出 | 157 → 331 | 31 → 85 |
| 新增 / 丢失输出 | 174 / 0 | 54 / 0 |
| 预测变化样本 | 174 | 54 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 0 → 0 | 0 → 0 |
| 概率变化样本 | 331 | 83 |
| 最大概率差的均值 | 0.024495 | 0.051541 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 13.21% | 36.32% |
| 全量 Macro-F1 | 13.21% | 36.96% |

验证集：修复 49 · 退化 0 · 新增误标 5


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_real_daily_cumulative | 144 | 50 |
| lf_fake_sensational_rumor | 6 | 6 |
| lf_fake_heroic_short | 68 | 8 |
| lf_real_briefing_speaker | 64 | 15 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| Snorkel/metrics.json | 51308d57c23b42d770fb14ada1af08738c7dd39662c8b0da9fed3b82da0eec8c | ca70c1f4b0c28dd2330d876ff298ec471d807ce1d9ca9f977f24653edfdecb1c |
| results/lf_votes.csv | 9507253619ceff7f7bdf9b70de1a441b19c9351784b9fbd7720dcd31c424c4b5 | 7b1d988bba91644939cf35212bee0cfd19ec95c349fd610f3b3ff3842ef72c8d |
| Snorkel/weak_labels.csv | 243d281c8abdeb1330f35abd78704528f71ba34df11db005caf183bf4eadc912 | 7834d462f2ffb6213735678783d9a2451e450226014a1d435202ae98d86db7c6 |

</details>
