# BERT 下游结果

更新时间 2026-12-06T20:04:48+08:00。

| 任务 | LF 版本 | 聚合器 | 模型 | 训练数 | LF 验证 Macro-F1 | 验证 Macro-F1 | 测试准确率 | 测试 Macro-F1 |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| YouTube | [v5](versions/v5/simple_vote/bert_base_cased_results/report.md) | simple_vote | bert | 980 | 86.35% | 94.95% | 95.20% | 95.15% |
| YouTube | [v5](versions/v5/Snorkel/bert_base_cased_results/report.md) | Snorkel | bert | 996 | 79.82% | 94.07% | 95.60% | 95.56% |

<!-- bert-summary-data
{"generated_at": "2026-12-06T20:04:48+08:00", "results": [{"task": "YouTube", "version": "v5", "aggregator": "simple_vote", "model": "bert", "lf_valid_macro_f1": 0.8635177687809267, "train_used": 980, "valid_macro_f1": 0.9494949494949495, "test_accuracy": 0.952, "test_macro_f1": 0.9514751552795031, "report": "versions/v5/simple_vote/bert_base_cased_results/report.md"}, {"task": "YouTube", "version": "v5", "aggregator": "Snorkel", "model": "bert", "lf_valid_macro_f1": 0.7982058716926423, "train_used": 996, "valid_macro_f1": 0.9407407407407408, "test_accuracy": 0.956, "test_macro_f1": 0.9555555555555555, "report": "versions/v5/Snorkel/bert_base_cased_results/report.md"}]}
-->
