# BERT 下游结果

更新时间 2026-12-06T20:22:39+08:00。

| 任务 | LF 版本 | 聚合器 | 模型 | 训练数 | LF 验证 Macro-F1 | 验证 Macro-F1 | 测试准确率 | 测试 Macro-F1 |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| IMDb | [v4](versions/v4/simple_vote/bert_base_cased_results/report.md) | simple_vote | bert | 14,265 | 73.74% | 84.16% | 83.80% | 83.80% |
| IMDb | [v4](versions/v4/Snorkel/bert_base_cased_results/report.md) | Snorkel | bert | 15,246 | 73.88% | 83.92% | 83.16% | 83.16% |

<!-- bert-summary-data
{"generated_at": "2026-12-06T20:22:39+08:00", "results": [{"task": "IMDb", "version": "v4", "aggregator": "simple_vote", "model": "bert", "lf_valid_macro_f1": 0.7373543561796247, "train_used": 14265, "valid_macro_f1": 0.8415771871149446, "test_accuracy": 0.838, "test_macro_f1": 0.8379993519974079, "report": "versions/v4/simple_vote/bert_base_cased_results/report.md"}, {"task": "IMDb", "version": "v4", "aggregator": "Snorkel", "model": "bert", "lf_valid_macro_f1": 0.7387775504567198, "train_used": 15246, "valid_macro_f1": 0.839176841465171, "test_accuracy": 0.8316, "test_macro_f1": 0.8315993263973056, "report": "versions/v4/Snorkel/bert_base_cased_results/report.md"}]}
-->
