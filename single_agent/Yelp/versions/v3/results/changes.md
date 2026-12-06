# v2 → v3

本轮决策：新增 LF。本轮优先提升低覆盖：新增高精度通用正/负向、负向服务、负向价格和负向复访/推荐规则，覆盖现有服务/产品/复访规则未命中的明显总结性表达。主要风险是混合评论中正负信号同时触发导致弃权或冲突，因此各规则加入否定与正向例外，避免把“not disappointed”“cannot recommend enough”等误判。

| 操作 | LF | 原因 |
| --- | --- | --- |
| 新增 | `lf_positive_general` | 覆盖现有规则漏掉的第一人称喜爱、推荐、不错体验、无投诉、值得一试等正向总结表达，并对强负向词和否定例外先弃权。 |
| 新增 | `lf_negative_general` | 覆盖明显负向总结词与“not a fan、waste、never again、would not recommend”等表达，同时避开“not bad/cannot recommend enough”等正向例外。 |
| 新增 | `lf_negative_service_general` | 现有 lf_negative_service 覆盖过低，新增更直接的服务/员工/等待/错单负向模式，并避开“not rude/not slow”等否定。 |
| 新增 | `lf_negative_value` | 价格抱怨是常见整体负向信号，新增 overpriced、not worth、rip off、价格过高等等模式，并避开 reasonable/good value 等正向价格表达。 |
| 新增 | `lf_negative_return_general` | 补充不会再来、不推荐、劝退等复访/推荐负向模式，重点覆盖现有规则漏掉的“don't think I'll ever go back、probably won't return”等表达。 |
