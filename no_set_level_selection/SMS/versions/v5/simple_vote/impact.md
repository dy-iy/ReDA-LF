# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 4571 | 500 |
| 投票变化样本 | 1894 | 209 |
| LF 覆盖 | 2865 → 3625 | 322 → 397 |
| LF 新增 / 丢失覆盖 | 764 / 4 | 77 / 2 |
| 聚合输出 | 2842 → 3608 | 319 → 395 |
| 新增 / 丢失输出 | 776 / 10 | 79 / 3 |
| 预测变化样本 | 787 | 82 |
| 类别翻转 | 1 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 40 → 33 | 4 → 3 |
| 概率变化样本 | 804 | 82 |
| 最大概率差的均值 | 0.087191 | 0.082000 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 63.20% | 79.00% |
| 全量 Macro-F1 | 83.17% | 91.49% |

验证集：修复 79 · 退化 0 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_ham_lexicon_balance_personal | 24 | 4 |
| lf_ham_short_casual_no_commercial | 1435 | 157 |
| lf_ham_casual_ack_short | 564 | 63 |
| lf_spam_adult_ring_cost | 64 | 5 |
| lf_ham_casual_particles | 266 | 32 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 02b4b147179220cb1ecc511d65d3ca7fc3aef93a048a1e58c1458b9ff1f145f3 | e342411696e1560a641c0a3a5e8c492bf545a87b4f2406ff126603bb5e7e82be |
| results/lf_votes.csv | d279161a949a21719ed666719c017909af3c26ce522c412474f3c9abf398e550 | aacba8714de46a350d677b06407cf816c51af26836955bcb4ee360ca32ff5577 |
| simple_vote/weak_labels.csv | 9012d468f30d92128d22f8e29324a8e3e8e8162d30ac7fade2170c2a029cfdf8 | 4c3280e52ee06e5b408d35122617dc523b7b35de21c32e0d77579ba6a2fe8cd2 |

</details>
