# v4 → v5 · Snorkel

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 12000 |
| 投票变化样本 | 19969 | 2272 |
| LF 覆盖 | 54045 → 59021 | 6404 → 6926 |
| LF 新增 / 丢失覆盖 | 5300 / 324 | 609 / 87 |
| 聚合输出 | 54045 → 59021 | 6404 → 6926 |
| 新增 / 丢失输出 | 5300 / 324 | 609 / 87 |
| 预测变化样本 | 9480 | 1046 |
| 类别翻转 | 3856 | 350 |
| 投票未变但聚合预测变化 | 1562 | 131 |
| LF 冲突 | 2693 → 4165 | 304 → 487 |
| 概率变化样本 | 59120 | 6996 |
| 最大概率差的均值 | 0.068710 | 0.062386 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 46.48% | 47.33% |
| 全量 Macro-F1 | 60.49% | 59.80% |

验证集：修复 386 · 退化 283 · 新增误标 534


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
| Snorkel/metrics.json | 8faaaebb5b452638fbd01acc6973cea5d0bf5886b00e6af17bc9a0657aa327de | c1491db426549350a701b849ccfb6f652b4359a210b3b01823af551c20db37af |
| results/lf_votes.csv | 59364d64d4b073700c5e7973654b423e24c1767a282afa949894018161c63f61 | 7ee84e5752b278d5cb22c1d16244bc5b93e7c7b0895ce9b34b2fd19a957d76a3 |
| Snorkel/weak_labels.csv | fdc6b6cd0ad6e8ce74ae7eee4240878101ebecdf539ea71bec3358272b431605 | 47b2837e41c4ece8c91c53dbf83298be27d0161b06f7d09a5815647bb1da2436 |

</details>
