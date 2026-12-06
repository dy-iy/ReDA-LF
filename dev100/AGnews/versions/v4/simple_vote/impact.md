# v3 → v4 · simple_vote

| 指标 | 训练集 | 验证集 |
| --- | ---: | ---: |
| 样本数 | 96000 | 100 |
| 投票变化样本 | 5492 | 11 |
| LF 覆盖 | 54068 → 55781 | 69 → 73 |
| LF 新增 / 丢失覆盖 | 1962 / 249 | 6 / 2 |
| 聚合输出 | 52209 → 54059 | 65 → 70 |
| 新增 / 丢失输出 | 2285 / 435 | 7 / 2 |
| 预测变化样本 | 2726 | 9 |
| 类别翻转 | 6 | 0 |
| 投票未变但聚合预测变化 | 0 | 0 |
| LF 冲突 | 2743 → 2412 | 6 → 4 |
| 概率变化样本 | 3002 | 10 |
| 最大概率差的均值 | 0.020504 | 0.068333 |

| 验证指标 | 修改前 | 修改后 |
| --- | ---: | ---: |
| 全量准确率 | 60.00% | 66.00% |
| 全量 Macro-F1 | 71.39% | 76.91% |

验证集：修复 6 · 退化 0 · 新增误标 1


| LF | 训练集投票变化 | 验证集投票变化 |
| --- | ---: | ---: |
| lf_sports_match_lexicon | 918 | 4 |
| lf_biz_ownership_sale | 1031 | 3 |
| lf_world_law_enforcement | 2134 | 2 |
| lf_tech_space_science | 1208 | 1 |
| lf_biz_manufacturing_ops | 218 | 1 |

<details>
<summary>比较依据</summary>

概率变化阈值 1e-06。

| 输入 | 修改前 SHA-256 | 修改后 SHA-256 |
| --- | --- | --- |
| simple_vote/metrics.json | 8c8350702fef19b6a501f37491d23961d8b4e7578e6a11e1c1c142f61a910916 | aef6b31f753b989676da75c511f2ee23e777789e51ca0de7cbddffe9bd2fba05 |
| results/lf_votes.csv | b56b90a652c66419243f3315f64a171a73f586ce49a26d39c269d1eeb3bbb1cf | 175c2e799f5abff5c9834e3108ec60dbb8be4ade75dcb406dd32ddd4c34fa0a8 |
| simple_vote/weak_labels.csv | 550fe2dd4a6c0bb8e78113ceb560cdd6eada9ac37a9604fc822b89930e0a1045 | f1d9a98d965b3a9765c01c0a2a07d4500dc629418756cf396fbe87bca028dfa1 |

</details>
