# BERT 下游结果

更新时间 2026-12-06T20:03:54+08:00。

| 任务 | LF 版本 | 聚合器 | 模型 | 训练数 | LF 验证 Macro-F1 | 验证 Macro-F1 | 测试准确率 | 测试 Macro-F1 |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| SMS | [v8](versions/v8/simple_vote/bert_base_cased_results/report.md) | simple_vote | bert | 3,857 | 94.25% | 97.75% | 98.80% | 97.31% |
| SMS | [v8](versions/v8/Snorkel/bert_base_cased_results/report.md) | Snorkel | bert | 3,874 | 94.13% | 96.42% | 99.00% | 97.77% |

<!-- bert-summary-data
{"generated_at": "2026-12-06T20:03:54+08:00", "results": [{"task": "SMS", "version": "v8", "aggregator": "simple_vote", "model": "bert", "lf_valid_macro_f1": 0.9424846248462484, "train_used": 3857, "valid_macro_f1": 0.9774512721992226, "test_accuracy": 0.988, "test_macro_f1": 0.9731221330275229, "report": "versions/v8/simple_vote/bert_base_cased_results/report.md"}, {"task": "SMS", "version": "v8", "aggregator": "Snorkel", "model": "bert", "lf_valid_macro_f1": 0.9413496932515337, "train_used": 3874, "valid_macro_f1": 0.9641628440366973, "test_accuracy": 0.99, "test_macro_f1": 0.9777498909744657, "report": "versions/v8/Snorkel/bert_base_cased_results/report.md"}]}
-->
