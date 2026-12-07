# Youtube_Collusion_Scam / v7 / simple_vote / bert

训练 843/1,256 条非弃权硬弱标签；seed=42。

LF 版本按验证集全量 Macro-F1 选择，同分取较早版本。下游按验证集协同诈骗类 F1 选检查点；测试集仅作最终评价。

| 集合 | Accuracy | Macro-F1 | no collusion scam F1 | collusion scam F1 |
| --- | ---: | ---: | ---: | ---: |
| valid | 97.73% | 97.68% | 98.02% | 97.34% |
| test | 95.93% | 95.84% | 96.47% | 95.20% |

训练输入与验证/测试完全相同的记录数：{'valid': 0, 'test': 0}。沿用冻结划分，不另行去重。

配置、输入哈希、训练 ID/弱标签、候选版本和逐轮结果见同目录 JSON/CSV。

最长 512 个 token，超长评论串保留开头和结尾。各集合的截断数见 metrics.json。
