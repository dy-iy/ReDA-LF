# v1 → v2 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 20000 | 2500 |
| 投票变化样本 | 2659 | 348 |
| LF 覆盖 | 2815 → 4452 | 337 → 572 |
| LF 新增 / 丢失覆盖 | 1637 / 0 | 235 / 0 |
| 聚合输出 | 2771 → 4370 | 324 → 559 |
| 新增 / 丢失输出 | 1639 / 40 | 238 / 3 |
| 预测变化样本 | 1681 | 241 |
| 类别翻转 | 2 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 46 → 117 | 13 → 18 |
| 概率变化样本 | 1694 | 242 |
| 最大概率差的均值 | 0.041892 | 0.047800 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 11.68% | 19.52% |
| 全量 Macro-F1 | 20.68% | 31.88% |

验证集：修复 196 · 退化 0 · 新增误标 42


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_negative_direct_verdict | 536 | 65 |
| lf_positive_direct_verdict | 370 | 68 |
| lf_positive_personal_enjoyment | 670 | 78 |
| lf_negative_not_recommend | 528 | 75 |
| lf_positive_recommended | 722 | 85 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 214c580283b09988f1e51972bcc8037c0a03f13d05c054b39110d415c40fccea | cf9e076f54082767950ff415c0ce17dbbced832bb6f2ec7139ed82ae4cbda74d |
| results/lf_votes.csv | cba248aabc7f5b84cb299bba609ef3658a4eadc8cdb742b80bb1bc13db408cb6 | a9f4ae47655dd1a81c3545d24415ad183526ff4708511a0a30629b87296b806a |
| simple_vote/weak_labels.csv | 5b194fca1e687d65a15177fd30f3f038d89604534fe7ff0cef1f4bf84630c113 | 29567625e33b4f6e3e23a446480868acecd6ad04ec7fe30983475c92ac2d5619 |

</details>
