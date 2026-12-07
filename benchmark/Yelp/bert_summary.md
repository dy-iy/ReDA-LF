# BERT 下游结果

更新时间 2026-12-06T20:47:10+08:00。

| 任务 | LF 版本 | 聚合器 | 模型 | 训练数 | LF 验证 Macro-F1 | 验证 Macro-F1 | 测试准确率 | 测试 Macro-F1 |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Yelp | [v7](versions/v7/simple_vote/bert_base_cased_results/report.md) | simple_vote | bert | 20,738 | 74.69% | 89.23% | 89.39% | 89.27% |
| Yelp | [v7](versions/v7/Snorkel/bert_base_cased_results/report.md) | Snorkel | bert | 21,604 | 71.87% | 86.58% | 87.97% | 87.79% |

<!-- bert-summary-data
{"generated_at": "2026-12-06T20:47:10+08:00", "results": [{"task": "Yelp", "version": "v7", "aggregator": "simple_vote", "model": "bert", "lf_valid_macro_f1": 0.7468952504626521, "train_used": 20738, "valid_macro_f1": 0.8923472210708214, "test_accuracy": 0.8939473684210526, "test_macro_f1": 0.8926796730717574, "report": "versions/v7/simple_vote/bert_base_cased_results/report.md"}, {"task": "Yelp", "version": "v7", "aggregator": "Snorkel", "model": "bert", "lf_valid_macro_f1": 0.7187466190630747, "train_used": 21604, "valid_macro_f1": 0.8658178606560214, "test_accuracy": 0.8797368421052632, "test_macro_f1": 0.8778765655987301, "report": "versions/v7/Snorkel/bert_base_cased_results/report.md"}]}
-->
