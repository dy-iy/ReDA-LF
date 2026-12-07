# BERT 下游结果

更新时间 2026-12-06T21:22:21+08:00。

| 任务 | LF 版本 | 聚合器 | 模型 | 训练数 | LF 验证 Macro-F1 | 验证 Macro-F1 | 测试准确率 | 测试 Macro-F1 |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| EDOS | [v10](versions/v10/simple_vote/bert_base_cased_results/report.md) | simple_vote | bert | 6,462 | 52.34% | 71.67% | 79.72% | 72.45% |
| EDOS | [v10](versions/v10/Snorkel/bert_base_cased_results/report.md) | Snorkel | bert | 6,521 | 45.48% | 57.21% | 59.27% | 56.96% |

<!-- bert-summary-data
{"generated_at": "2026-12-06T21:22:21+08:00", "results": [{"task": "EDOS", "version": "v10", "aggregator": "simple_vote", "model": "bert", "lf_valid_macro_f1": 0.5234481666357191, "train_used": 6462, "valid_macro_f1": 0.7166584400626954, "test_accuracy": 0.79725, "test_macro_f1": 0.7245472627733353, "report": "versions/v10/simple_vote/bert_base_cased_results/report.md"}, {"task": "EDOS", "version": "v10", "aggregator": "Snorkel", "model": "bert", "lf_valid_macro_f1": 0.4548083602426342, "train_used": 6521, "valid_macro_f1": 0.5721055387851204, "test_accuracy": 0.59275, "test_macro_f1": 0.5696359824475414, "report": "versions/v10/Snorkel/bert_base_cased_results/report.md"}]}
-->
