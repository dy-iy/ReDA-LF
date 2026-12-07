# v4 → v5 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 19969 | 2272 |
| LF 覆盖 | 54045 → 59021 | 6404 → 6926 |
| LF 新增 / 丢失覆盖 | 5300 / 324 | 609 / 87 |
| 聚合输出 | 52617 → 56954 | 6208 → 6667 |
| 新增 / 丢失输出 | 5721 / 1384 | 665 / 206 |
| 预测变化样本 | 7162 | 879 |
| 类别翻转 | 57 | 8 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2693 → 4165 | 304 → 487 |
| 概率变化样本 | 8684 | 1049 |
| 最大概率差的均值 | 0.053523 | 0.052794 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 45.72% | 48.47% |
| 全量 Macro-F1 | 60.13% | 62.25% |

验证集：修复 433 · 退化 103 · 新增误标 240


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_world_politics | 3886 | 592 |
| lf_world_conflict_security_lb | 4387 | 396 |
| lf_tech_software_internet_lb | 7781 | 888 |
| lf_business_corporate_action_lb | 2530 | 267 |
| lf_tech_science_discovery_lb | 2440 | 269 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | e46c9f1f42d67b341c3e51de826f3b2d5a780259c4d8b07010f0bc7f923b29e3 | 1f2b3b23cb7529297fb45ce7fba1fcc22f23b4ddd7e0bdd796ab713bae17cf22 |
| results/lf_votes.csv | 59364d64d4b073700c5e7973654b423e24c1767a282afa949894018161c63f61 | 7ee84e5752b278d5cb22c1d16244bc5b93e7c7b0895ce9b34b2fd19a957d76a3 |
| simple_vote/weak_labels.csv | 50e0b6a15a67b0ade255eb2bb945f3235d19729feb93e453757d6b32204f185c | be36d0873c20f7722205aaff7793bc1df49ddd2a7584cbfeb684559f9b752e48 |

</details>
