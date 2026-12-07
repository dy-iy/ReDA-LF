# BERT 下游结果

更新时间 2026-12-06T21:18:37+08:00。

| 任务 | LF 版本 | 聚合器 | 模型 | 训练数 | LF 验证 Macro-F1 | 验证 Macro-F1 | 测试准确率 | 测试 Macro-F1 |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| AGnews | [v7](versions/v7/simple_vote/bert_base_cased_results/report.md) | simple_vote | bert | 52,283 | 64.54% | 85.60% | 85.64% | 85.77% |
| AGnews | [v7](versions/v7/Snorkel/bert_base_cased_results/report.md) | Snorkel | bert | 54,305 | 64.64% | 85.44% | 85.83% | 85.96% |

<!-- bert-summary-data
{"generated_at": "2026-12-06T21:18:37+08:00", "results": [{"task": "AGnews", "version": "v7", "aggregator": "simple_vote", "model": "bert", "lf_valid_macro_f1": 0.6454058350427677, "train_used": 52283, "valid_macro_f1": 0.8560032388029402, "test_accuracy": 0.8564166666666667, "test_macro_f1": 0.8577310012269496, "report": "versions/v7/simple_vote/bert_base_cased_results/report.md"}, {"task": "AGnews", "version": "v7", "aggregator": "Snorkel", "model": "bert", "lf_valid_macro_f1": 0.6464112531662893, "train_used": 54305, "valid_macro_f1": 0.8544339491203615, "test_accuracy": 0.8583333333333333, "test_macro_f1": 0.8595756246610967, "report": "versions/v7/Snorkel/bert_base_cased_results/report.md"}]}
-->
