# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 1256 | 308 |
| 投票变化样本 | 174 | 49 |
| LF 覆盖 | 711 → 728 | 227 → 231 |
| LF 新增 / 丢失覆盖 | 31 / 14 | 7 / 3 |
| 聚合输出 | 706 → 722 | 224 → 228 |
| 新增 / 丢失输出 | 31 / 15 | 7 / 3 |
| 预测变化样本 | 46 | 10 |
| 类别翻转 | 0 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 8 → 10 | 3 → 3 |
| 概率变化样本 | 47 | 10 |
| 最大概率差的均值 | 0.018087 | 0.016234 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 71.10% | 73.05% |
| 全量 Macro-F1 | 82.88% | 84.44% |

验证集：修复 7 · 退化 1 · 新增误标 0


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_market_mechanics_discussion | 65 | 18 |
| lf_asset_technical_debate | 3 | 1 |
| lf_altcoin_organic_chat_balance | 74 | 28 |
| lf_fiat_inflation_debate_balance | 24 | 7 |
| lf_private_channel_solicitation | 38 | 6 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e6a188d932672c3e021f29dcf05daf394f3d36d02d091f863a1f7f8712e90e22 | 9766f85dc4492f0652733c6bad9e42af55d7bc409b1be8114a01d3f997730124 |
| results/lf_votes.csv | 887bee349c27b1c65e10547449c3d70f08c4c2fd9cf65f5f8d562ba7f672328e | f8cd16aed5d2bc92dbcacce619d2ed0949fc6e0f1d92042170d45901b41c2650 |
| simple_vote/weak_labels.csv | 56804c972eaa14ae2768bc97726a1efcd3847e28e34311454a67d61ff0eae449 | 602542fbb9a23f24169782984919982026b04a48021570eb409f6b42b828102d |

</details>
