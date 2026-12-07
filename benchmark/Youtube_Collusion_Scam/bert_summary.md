# BERT 下游结果

更新时间 2026-12-06T21:25:03+08:00。

| 任务 | LF 版本 | 聚合器 | 模型 | 训练数 | LF 验证 Macro-F1 | 验证 Macro-F1 | 测试准确率 | 测试 Macro-F1 |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Youtube_Collusion_Scam | [v7](versions/v7/Snorkel/bert_base_cased_results/report.md) | Snorkel | bert | 846 | 92.35% | 97.69% | 97.34% | 97.30% |
| Youtube_Collusion_Scam | [v7](versions/v7/simple_vote/bert_base_cased_results/report.md) | simple_vote | bert | 843 | 92.19% | 97.68% | 95.93% | 95.84% |

<!-- bert-summary-data
{"generated_at": "2026-12-06T21:25:03+08:00", "results": [{"task": "Youtube_Collusion_Scam", "version": "v7", "aggregator": "Snorkel", "model": "bert", "lf_valid_macro_f1": 0.9234639574262216, "train_used": 846, "valid_macro_f1": 0.9768627324726613, "test_accuracy": 0.97339593114241, "test_macro_f1": 0.9730141971705026, "report": "versions/v7/Snorkel/bert_base_cased_results/report.md"}, {"task": "Youtube_Collusion_Scam", "version": "v7", "aggregator": "simple_vote", "model": "bert", "lf_valid_macro_f1": 0.9218852518772327, "train_used": 843, "valid_macro_f1": 0.9767770010448196, "test_accuracy": 0.9593114241001565, "test_macro_f1": 0.9583517166693406, "report": "versions/v7/simple_vote/bert_base_cased_results/report.md"}]}
-->
