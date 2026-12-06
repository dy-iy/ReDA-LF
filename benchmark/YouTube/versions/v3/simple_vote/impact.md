# v2 → v3 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1686 | 120 |
| 投票变化样本 | 70 | 8 |
| LF 覆盖 | 864 → 885 | 73 → 79 |
| LF 新增 / 丢失覆盖 | 21 / 0 | 6 / 0 |
| 聚合输出 | 863 → 863 | 72 → 77 |
| 新增 / 丢失输出 | 22 / 22 | 6 / 1 |
| 预测变化样本 | 44 | 7 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 1 → 24 | 1 → 2 |
| 概率变化样本 | 45 | 7 |
| 最大概率差的均值 | 0.013049 | 0.029167 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 58.33% | 63.33% |
| 全量 Macro-F1 | 72.62% | 76.89% |

验证集：修复 6 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_video_opinion | 6 | 1 |
| lf_nostalgia_time_reflection_ham | 37 | 4 |
| lf_urgency_social_proof_promo | 7 | 2 |
| lf_comment_bait_spam | 27 | 3 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | ee0f5f869a6fb72c4b2f243fed36e07ea5b1433426692d60b4cad8a44533fdae | 4f4869c1e181fda4c3f61009f447e6c823d363b84839126585dd99bf3545f3bf |
| results/lf_votes.csv | 5d912d16276d1a157e9790f94b88dfcad16f763498aaf99b821453ad9f61f78a | 764e6e3275fcf3b500539bb547abca962d3fa2bf1f6670ba9f70717038c58ae7 |
| simple_vote/weak_labels.csv | 4e7e82c84dbd9960a1c7e2e3ca57e47bb98b388d9a2fbb1dd9dd25057be3a09c | 8c38a8319ff6d8dc0f71b8957a7eacf1f84536938dd2eb467839a4854819cc98 |

</details>
